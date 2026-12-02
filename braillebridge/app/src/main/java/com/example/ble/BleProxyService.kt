package com.example.ble

import android.annotation.SuppressLint
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothManager
import android.bluetooth.BluetoothProfile
import android.bluetooth.le.ScanCallback
import android.bluetooth.le.ScanResult
import android.bluetooth.le.ScanSettings
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.content.pm.ServiceInfo
import android.os.Binder
import android.os.Build
import android.os.Handler
import android.os.IBinder
import android.os.Looper
import android.os.SystemClock
import android.util.Log
import androidx.core.app.NotificationCompat
import com.example.MainActivity
import com.example.data.SettingsStore
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asSharedFlow
import kotlinx.coroutines.flow.asStateFlow
import java.util.concurrent.ConcurrentHashMap

data class ScannedBleDevice(
    val device: BluetoothDevice,
    val name: String,
    val address: String,
    val rssi: Int
)

sealed class BleEvent {
    data class DeviceConnected(val address: String, val name: String?) : BleEvent()
    data class DeviceDisconnected(val address: String) : BleEvent()
    data class IncomingLine(val address: String, val line: String) : BleEvent()
    data class IncomingChars(val address: String, val chars: String) : BleEvent()

    data class Debug(val message: String) : BleEvent()
}

class BleProxyService : Service() {

    companion object {
        const val TAG = "BleProxyService"
        const val CHANNEL_ID = "bb_ble_service_channel"
        const val NOTIFICATION_ID = 101

        @Volatile
        var instance: BleProxyService? = null
            private set

        const val NUS_UUID_PREFIX = "6e400001"
        const val HID_UUID_PREFIX = "00001812"

        fun isBrailleDeviceName(rawName: String?, hasNus: Boolean = false): Boolean {
            if (hasNus) return true
            if (rawName.isNullOrBlank()) return false
            val low = rawName.trim().lowercase()
            return low.contains("braille") ||
                   low.contains("braile") ||
                   low.contains("bridge") ||
                   low.contains("brdge") ||
                   low.contains("esp32")
        }

        fun normalizeBleDeviceName(rawName: String?, hasHid: Boolean = false): String {
            val s = rawName?.trim().orEmpty()
            if (s.isEmpty() || s.equals("Unknown", ignoreCase = true)) return "Unknown"
            val low = s.lowercase()
            val compact = low.replace(Regex("[\\s_\\-]+"), "")

            if (s == "BrailleBridge 3" || compact in setOf(
                    "braillebridge3", "brailebridge3", "brailebrdge3", "braillebrdge3"
                )
            ) {
                return "BrailleBridge 3"
            }

            if (s == "BrailleBridge 2" && !hasHid) {
                return "BrailleBridge 2"
            }

            if (compact in setOf(
                    "brailebrdge2", "brailebridge2", "braillebrdge2", "braillebridge2",
                    "braillebridge", "brailebridge", "brailebrdge", "braillebrdge",
                    "braillebridge1", "brailebridge1", "brailebrdge1", "braillebrdge1"
                ) || (hasHid && (low.contains("brail") || low.contains("brdg")))
            ) {
                return "BrailleBridge 1"
            }

            return s
        }

        fun deviceSortRank(name: String): Int = when {
            name == "BrailleBridge 1" -> 0
            name == "BrailleBridge 2" -> 1
            name == "BrailleBridge 3" -> 2
            isBrailleDeviceName(name) -> 3
            name != "Unknown" && name.isNotBlank() -> 4
            else -> 5
        }
    }

    private val binder = LocalBinder()
    inner class LocalBinder : Binder() {
        fun getService(): BleProxyService = this@BleProxyService
    }

    private val connections = ConcurrentHashMap<String, BleDeviceConn>()
    private lateinit var settingsStore: SettingsStore
    private var bluetoothAdapter: BluetoothAdapter? = null
    private var bluetoothManager: BluetoothManager? = null

    private val deviceMap = ConcurrentHashMap<String, ScannedBleDevice>()
    private var lastScanEmitTime = 0L

    private val _scannedDevices = MutableStateFlow<List<ScannedBleDevice>>(emptyList())
    val scannedDevices = _scannedDevices.asStateFlow()

    private val _events = MutableSharedFlow<BleEvent>(extraBufferCapacity = 64)
    val events = _events.asSharedFlow()

    private val _connectedCount = MutableStateFlow(0)
    val connectedCount = _connectedCount.asStateFlow()

    private val handler = Handler(Looper.getMainLooper())
    private var isScanning = false
    private var isHighDutyScan = false
    private var periodicScanRunnable: Runnable? = null

    private val nativeBluetoothReceiver = object : BroadcastReceiver() {
        override fun onReceive(context: Context, intent: Intent) {
            val action = intent.action ?: return
            Log.d(TAG, "Native Bluetooth broadcast received: $action")
            when (action) {
                BluetoothDevice.ACTION_ACL_CONNECTED -> {
                    val device: BluetoothDevice? = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
                        intent.getParcelableExtra(BluetoothDevice.EXTRA_DEVICE, BluetoothDevice::class.java)
                    } else {
                        @Suppress("DEPRECATION")
                        intent.getParcelableExtra(BluetoothDevice.EXTRA_DEVICE)
                    }
                    device?.let { handleNativeConnectedDevice(it) }
                }
                BluetoothDevice.ACTION_BOND_STATE_CHANGED -> {
                    val bondState = intent.getIntExtra(BluetoothDevice.EXTRA_BOND_STATE, BluetoothDevice.BOND_NONE)
                    if (bondState == BluetoothDevice.BOND_BONDED) {
                        val device: BluetoothDevice? = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
                            intent.getParcelableExtra(BluetoothDevice.EXTRA_DEVICE, BluetoothDevice::class.java)
                        } else {
                            @Suppress("DEPRECATION")
                            intent.getParcelableExtra(BluetoothDevice.EXTRA_DEVICE)
                        }
                        device?.let { handleNativeConnectedDevice(it) }
                    }
                }
                BluetoothAdapter.ACTION_CONNECTION_STATE_CHANGED -> {
                    val state = intent.getIntExtra(BluetoothAdapter.EXTRA_CONNECTION_STATE, BluetoothAdapter.STATE_DISCONNECTED)
                    if (state == BluetoothAdapter.STATE_CONNECTED) {
                        val device: BluetoothDevice? = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
                            intent.getParcelableExtra(BluetoothDevice.EXTRA_DEVICE, BluetoothDevice::class.java)
                        } else {
                            @Suppress("DEPRECATION")
                            intent.getParcelableExtra(BluetoothDevice.EXTRA_DEVICE)
                        }
                        if (device != null) {
                            handleNativeConnectedDevice(device)
                        } else {
                            checkSystemConnectedDevices()
                        }
                    }
                }

                // set — including the OS's own HID-host connection to BrailleBridge.

                "android.bluetooth.action.GATT_CONNECTED_DEVICES_CHANGED" -> {
                    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
                        checkSystemConnectedDevices()
                    }
                }
                BluetoothAdapter.ACTION_STATE_CHANGED -> {
                    val state = intent.getIntExtra(BluetoothAdapter.EXTRA_STATE, BluetoothAdapter.ERROR)
                    if (state == BluetoothAdapter.STATE_ON) {
                        checkSystemConnectedDevices()
                        startPeriodicScanner()
                    }
                }
            }
        }
    }

    private val scanCallback = object : ScanCallback() {
        @SuppressLint("MissingPermission")
        override fun onScanResult(callbackType: Int, result: ScanResult) {
            val device = result.device ?: return
            val rawName = result.scanRecord?.deviceName ?: device.name ?: "Unknown"
            val uuids = result.scanRecord?.serviceUuids?.map { it.uuid.toString().lowercase() }.orEmpty()
            val hasHid = uuids.any { it.startsWith(HID_UUID_PREFIX) }
            val hasNus = uuids.any { it.startsWith(NUS_UUID_PREFIX) }
            val name = normalizeBleDeviceName(rawName, hasHid)
            val address = device.address
            val rssi = result.rssi

            val isNew = !deviceMap.containsKey(address)
            deviceMap[address] = ScannedBleDevice(device, name, address, rssi)

            val now = SystemClock.uptimeMillis()

            if (isNew || now - lastScanEmitTime > 1200L) {
                lastScanEmitTime = now
                _scannedDevices.value = deviceMap.values.sortedWith(
                    compareBy<ScannedBleDevice> { deviceSortRank(it.name) }
                        .thenByDescending { it.rssi }
                )
            }

            if (isBrailleDeviceName(rawName, hasNus) && (connections[address]?.isConnected != true)) {
                val assignments = settingsStore.getAssignments()
                val isAssigned = assignments.containsValue(address)
                val noActiveConnection = connections.values.none { it.isConnected }
                if (isAssigned || noActiveConnection) {
                    val assignedStudentName = assignments.entries.find { it.value == address }?.key
                    Log.d(TAG, "Auto-connecting discovered device: '$name' ($address) for student: $assignedStudentName")
                    _events.tryEmit(BleEvent.Debug("[BLE] Scan found '$name' — auto-connecting"))
                    connectDevice(device, assignedStudentName)
                }
            }
        }

        override fun onScanFailed(errorCode: Int) {
            Log.e(TAG, "BLE Scan failed: $errorCode")
            isScanning = false
        }
    }

    override fun onCreate() {
        super.onCreate()
        instance = this
        settingsStore = SettingsStore(this)
        _events.tryEmit(BleEvent.Debug("[BLE] BLE service started"))

        bluetoothManager = getSystemService(Context.BLUETOOTH_SERVICE) as? BluetoothManager
        bluetoothAdapter = bluetoothManager?.adapter

        createNotificationChannel()
        promoteToForeground()

        val filter = IntentFilter().apply {
            addAction(BluetoothDevice.ACTION_ACL_CONNECTED)
            addAction(BluetoothDevice.ACTION_ACL_DISCONNECTED)
            addAction(BluetoothDevice.ACTION_BOND_STATE_CHANGED)
            addAction(BluetoothAdapter.ACTION_CONNECTION_STATE_CHANGED)
            addAction(BluetoothAdapter.ACTION_STATE_CHANGED)
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {

                addAction("android.bluetooth.action.GATT_CONNECTED_DEVICES_CHANGED")
            }
        }
        try {
            registerReceiver(nativeBluetoothReceiver, filter)
        } catch (e: Exception) {
            Log.e(TAG, "Failed to register nativeBluetoothReceiver", e)
        }

        checkSystemConnectedDevices()

        startPeriodicScanner()
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        updateNotification()
        checkSystemConnectedDevices()
        return START_STICKY
    }

    override fun onBind(intent: Intent?): IBinder = binder

    override fun onDestroy() {
        super.onDestroy()
        try {
            unregisterReceiver(nativeBluetoothReceiver)
        } catch (e: Exception) {

        }
        stopScan()
        periodicScanRunnable?.let { handler.removeCallbacks(it) }
        handler.removeCallbacksAndMessages(null)
        connections.values.forEach { it.disconnect() }
        connections.clear()
        deviceMap.clear()
        instance = null
    }

    private fun isBrailleBridgeDevice(name: String?): Boolean {
        return isBrailleDeviceName(name)
    }

    @SuppressLint("MissingPermission")
    fun handleNativeConnectedDevice(device: BluetoothDevice) {
        val name = try { device.name ?: "" } catch (e: SecurityException) { "" }
        val address = device.address

        Log.d(TAG, "Native device connected: '$name' ($address)")

        if (!isBrailleBridgeDevice(name)) {
            return
        }
        if (!connections.containsKey(address) || connections[address]?.isConnected != true) {
            Log.d(TAG, "Auto picking up native BrailleBridge connection: '$name' ($address)")
            _events.tryEmit(BleEvent.Debug("[BLE] Native BT connect: '$name' — picking up"))
            connectDevice(device)
        }
    }

    @SuppressLint("MissingPermission")
    fun checkSystemConnectedDevices() {
        val adapter = bluetoothAdapter ?: return
        if (!adapter.isEnabled) return

        //    now (covers the OS's own HID-host connection to BrailleBridge, where

        try {
            val manager = bluetoothManager
            if (manager != null) {
                val connectedGatt = manager.getConnectedDevices(BluetoothProfile.GATT)
                for (dev in connectedGatt) {
                    val name = try { dev.name ?: "" } catch (e: SecurityException) { "" }
                    if (isBrailleBridgeDevice(name)) {
                        if (!connections.containsKey(dev.address) || connections[dev.address]?.isConnected != true) {
                            Log.d(TAG, "Auto-connecting system-connected GATT device: '$name' (${dev.address})")
                            connectDevice(dev)
                        }
                    }
                }
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error checking connected GATT devices", e)
        }

        try {
            val bonded = adapter.bondedDevices
            if (bonded != null) {
                for (dev in bonded) {
                    val name = try { dev.name ?: "" } catch (e: SecurityException) { "" }
                    if (isBrailleBridgeDevice(name)) {
                        if (!connections.containsKey(dev.address) || connections[dev.address]?.isConnected != true) {
                            Log.d(TAG, "Auto-connecting bonded BrailleBridge device: '$name' (${dev.address})")
                            connectDevice(dev)
                        }
                    }
                }
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error checking bonded devices", e)
        }

        try {
            val assignments = settingsStore.getAssignments()
            for ((studentName, devAddr) in assignments) {
                if (!connections.containsKey(devAddr) || connections[devAddr]?.isConnected != true) {
                    val dev = try { adapter.getRemoteDevice(devAddr) } catch (e: Exception) { null }
                    if (dev != null) {
                        Log.d(TAG, "Connecting assigned student device: '$studentName' ($devAddr)")
                        connectDevice(dev, studentName)
                    }
                }
            }
        } catch (e: Exception) {
            Log.e(TAG, "Error checking assigned student devices", e)
        }
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                CHANNEL_ID,
                "BrailleBridge BLE Service",
                NotificationManager.IMPORTANCE_LOW
            ).apply {
                description = "Keeps Bluetooth Low Energy bridge active in background"
            }
            val manager = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
            manager.createNotificationChannel(channel)
        }
    }

    private fun buildNotification(count: Int): Notification {
        val pendingIntent = PendingIntent.getActivity(
            this,
            0,
            Intent(this, MainActivity::class.java),
            PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT
        )

        val contentText = if (count == 0) {
            "BrailleBridge BLE bridge active — Listening for devices"
        } else {
            "BrailleBridge BLE bridge active — $count device(s) connected"
        }

        return NotificationCompat.Builder(this, CHANNEL_ID)
            .setContentTitle("BrailleBridge")
            .setContentText(contentText)
            .setSmallIcon(android.R.drawable.stat_sys_data_bluetooth)
            .setContentIntent(pendingIntent)
            .setOngoing(true)
            .build()
    }

    fun promoteToForeground() {
        try {
            val count = connections.values.count { it.isConnected }
            val notification = buildNotification(count)
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                startForeground(
                    NOTIFICATION_ID,
                    notification,
                    ServiceInfo.FOREGROUND_SERVICE_TYPE_CONNECTED_DEVICE
                )
            } else {
                startForeground(NOTIFICATION_ID, notification)
            }
        } catch (e: SecurityException) {
            Log.w(TAG, "SecurityException starting foreground service: ${e.message}")
        } catch (e: Exception) {
            Log.e(TAG, "Error starting foreground service", e)
        }
    }

    private fun updateNotification() {
        val count = connections.values.count { it.isConnected }
        _connectedCount.value = count
        try {
            val manager = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
            manager.notify(NOTIFICATION_ID, buildNotification(count))
        } catch (e: Exception) {
            Log.w(TAG, "Error updating notification", e)
        }
    }

    @SuppressLint("MissingPermission")
    fun startScan(highDuty: Boolean = false) {
        val scanner = bluetoothAdapter?.bluetoothLeScanner ?: return
        if (isScanning) {
            if (isHighDutyScan == highDuty) return

            try {
                scanner.stopScan(scanCallback)
            } catch (_: Exception) {}
            isScanning = false
        }
        try {
            val settings = ScanSettings.Builder()
                .setScanMode(if (highDuty) ScanSettings.SCAN_MODE_LOW_LATENCY else ScanSettings.SCAN_MODE_LOW_POWER)
                .build()
            scanner.startScan(null, settings, scanCallback)
            isScanning = true
            isHighDutyScan = highDuty
        } catch (e: Exception) {
            Log.e(TAG, "startScan error", e)
        }
    }

    @SuppressLint("MissingPermission")
    fun stopScan() {
        val scanner = bluetoothAdapter?.bluetoothLeScanner ?: return
        if (!isScanning) return
        try {
            scanner.stopScan(scanCallback)
        } catch (e: Exception) {
            Log.e(TAG, "stopScan error", e)
        }
        isScanning = false
        isHighDutyScan = false
    }

    fun startManualScan() {
        startScan(highDuty = true)

        handler.postDelayed({
            if (isScanning && isHighDutyScan) {
                stopScan()
                startScan(highDuty = false)
            }
        }, 7000)
    }

    private fun startPeriodicScanner() {
        periodicScanRunnable?.let { handler.removeCallbacks(it) }
        val r = object : Runnable {
            override fun run() {
            try {

                checkSystemConnectedDevices()

                val hasConnected = connections.values.any { it.isConnected }
                    if (!hasConnected) {
                        startScan(highDuty = false)
                        handler.postDelayed({
                            stopScan()
                        }, 4000)
                    }
                } catch (e: Exception) {

                }

                handler.postDelayed(this, 15000)
            }
        }
        periodicScanRunnable = r
        handler.post(r)
    }

    @SuppressLint("MissingPermission")
    fun connectDevice(device: BluetoothDevice, studentName: String? = null) {
        val address = device.address
        if (connections.containsKey(address)) {
            val existing = connections[address]
            if (existing != null && existing.isConnected) {
                return
            }
        }

        val rawDevName = try { device.name ?: "?" } catch (_: SecurityException) { "?" }
        val devName = normalizeBleDeviceName(rawDevName)
        Log.i(TAG, "connectDevice: $devName ($address)")
        _events.tryEmit(BleEvent.Debug("→ Connecting GATT to '$devName' ($address)"))

        val conn = BleDeviceConn(
            context = this,
            device = device,
            desiredName = studentName,
            onLine = { line ->
                _events.tryEmit(BleEvent.IncomingLine(address, line))
            },
            onChars = { chars ->
                _events.tryEmit(BleEvent.IncomingChars(address, chars))
            },
            onDebug = { msg ->
                Log.i(TAG, "conn: $msg")
                _events.tryEmit(BleEvent.Debug(msg))
            },
            onStateChange = { connected, devAddr ->
                updateNotification()
                if (connected) {
                    settingsStore.setLastDeviceAddress(devAddr)
                    _events.tryEmit(BleEvent.DeviceConnected(devAddr, devName))
                } else {
                    _events.tryEmit(BleEvent.DeviceDisconnected(devAddr))
                }
            }
        )

        connections[address] = conn
        conn.connect()
    }

    @SuppressLint("MissingPermission")
    fun connectDeviceByAddress(address: String, studentName: String? = null) {
        val dev = try {
            bluetoothAdapter?.getRemoteDevice(address)
        } catch (e: Exception) {
            null
        }
        if (dev != null) {
            connectDevice(dev, studentName)
        }
    }

    fun disconnectDevice(address: String) {
        val conn = connections.remove(address)
        conn?.disconnect()
        updateNotification()
    }

    fun isDeviceConnected(address: String): Boolean {
        return connections[address]?.isConnected == true
    }
}
