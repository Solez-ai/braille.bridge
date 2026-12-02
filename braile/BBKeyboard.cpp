#include "BBKeyboard.h"

#if defined(CONFIG_BT_ENABLED)

#include <BLEDevice.h>
#include <BLEUtils.h>
#include <BLEServer.h>
#include "BLE2902.h"
#include "BLEHIDDevice.h"
#include "HIDTypes.h"
#include <driver/adc.h>
#include "sdkconfig.h"

#include "esp_log.h"
static const char* LOG_TAG = "BLEDevice";

static portMUX_TYPE s_nusMux = portMUX_INITIALIZER_UNLOCKED;

static BBKeyboard* s_bbSelf = nullptr;

#define KEYBOARD_ID 0x01
#define MEDIA_KEYS_ID 0x02

static const uint8_t _hidReportDescriptor[] = {
  USAGE_PAGE(1),      0x01,
  USAGE(1),           0x06,
  COLLECTION(1),      0x01,

  REPORT_ID(1),       KEYBOARD_ID,
  USAGE_PAGE(1),      0x07,
  USAGE_MINIMUM(1),   0xE0,
  USAGE_MAXIMUM(1),   0xE7,
  LOGICAL_MINIMUM(1), 0x00,
  LOGICAL_MAXIMUM(1), 0x01,
  REPORT_SIZE(1),     0x01,
  REPORT_COUNT(1),    0x08,
  HIDINPUT(1),        0x02,
  REPORT_COUNT(1),    0x01,
  REPORT_SIZE(1),     0x08,
  HIDINPUT(1),        0x01,
  REPORT_COUNT(1),    0x05,
  REPORT_SIZE(1),     0x01,
  USAGE_PAGE(1),      0x08,
  USAGE_MINIMUM(1),   0x01,
  USAGE_MAXIMUM(1),   0x05,
  HIDOUTPUT(1),       0x02,
  REPORT_COUNT(1),    0x01,
  REPORT_SIZE(1),     0x03,
  HIDOUTPUT(1),       0x01,
  REPORT_COUNT(1),    0x06,
  REPORT_SIZE(1),     0x08,
  LOGICAL_MINIMUM(1), 0x00,
  LOGICAL_MAXIMUM(1), 0x65,
  USAGE_PAGE(1),      0x07,
  USAGE_MINIMUM(1),   0x00,
  USAGE_MAXIMUM(1),   0x65,
  HIDINPUT(1),        0x00,
  END_COLLECTION(0),

  USAGE_PAGE(1),      0x0C,
  USAGE(1),           0x01,
  COLLECTION(1),      0x01,
  REPORT_ID(1),       MEDIA_KEYS_ID,
  USAGE_PAGE(1),      0x0C,
  LOGICAL_MINIMUM(1), 0x00,
  LOGICAL_MAXIMUM(1), 0x01,
  REPORT_SIZE(1),     0x01,
  REPORT_COUNT(1),    0x10,
  USAGE(1),           0xB5,
  USAGE(1),           0xB6,
  USAGE(1),           0xB7,
  USAGE(1),           0xCD,
  USAGE(1),           0xE2,
  USAGE(1),           0xE9,
  USAGE(1),           0xEA,
  USAGE(2),           0x23, 0x02,
  USAGE(2),           0x94, 0x01,
  USAGE(2),           0x92, 0x01,
  USAGE(2),           0x2A, 0x02,
  USAGE(2),           0x21, 0x02,
  USAGE(2),           0x26, 0x02,
  USAGE(2),           0x24, 0x02,
  USAGE(2),           0x83, 0x01,
  USAGE(2),           0x8A, 0x01,
  HIDINPUT(1),        0x02,
  END_COLLECTION(0)
};

BBKeyboard::BBKeyboard(std::string deviceName, std::string deviceManufacturer, uint8_t batteryLevel)
    : hid(0)
    , deviceName(std::string(deviceName).substr(0, 15))
    , deviceManufacturer(std::string(deviceManufacturer).substr(0,15))
    , batteryLevel(batteryLevel) {
  for (int i = 0; i < NUS_EVENT_MAX; i++) _nusEvents[i] = 0;
  s_bbSelf = this;
}

void BBKeyboard::begin(void)
{
  BLEDevice::init(deviceName);

  // Larger ATT MTU so Bangla conjuncts and control lines notify in fewer
  // chunks. Does not affect HID or advertising.
  BLEDevice::setMTU(247);

  BLEServer* pServer = BLEDevice::createServer();
  pServer->setCallbacks(this);

  hid = new BLEHIDDevice(pServer);
  inputKeyboard = hid->inputReport(KEYBOARD_ID);
  outputKeyboard = hid->outputReport(KEYBOARD_ID);
  inputMediaKeys = hid->inputReport(MEDIA_KEYS_ID);

  outputKeyboard->setCallbacks(this);

  hid->manufacturer()->setValue(deviceManufacturer);

  hid->pnp(0x02, vid, pid, version);
  hid->hidInfo(0x00, 0x01);

  BLESecurity* pSecurity = new BLESecurity();
  pSecurity->setAuthenticationMode(ESP_LE_AUTH_REQ_SC_MITM_BOND);

  hid->reportMap((uint8_t*)_hidReportDescriptor, sizeof(_hidReportDescriptor));
  hid->startServices();

  // any normal secondary service. The HID service above is untouched.
  BLEService* nus = pServer->createService(BLEUUID(NUS_SERVICE_UUID));

  _nusTx = nus->createCharacteristic(BLEUUID(NUS_TX_UUID), BLECharacteristic::PROPERTY_NOTIFY);
  _nusTxCccd = new BLE2902();
  _nusTx->addDescriptor(_nusTxCccd);

  BLECharacteristic* nusRx = nus->createCharacteristic(BLEUUID(NUS_RX_UUID),
    BLECharacteristic::PROPERTY_WRITE | BLECharacteristic::PROPERTY_WRITE_NR);
  nusRx->setCallbacks(new BBKeyboardNusRxCallbacks());

  nus->start();

  advertising = pServer->getAdvertising();
  advertising->setAppearance(HID_KEYBOARD);
  advertising->addServiceUUID(hid->hidService()->getUUID());
  advertising->setScanResponse(false);
  advertising->start();
  hid->setBatteryLevel(batteryLevel);

  ESP_LOGD(LOG_TAG, "Advertising started!");
}

void BBKeyboard::end(void)
{
}

bool BBKeyboard::isConnected(void) {
  return this->connected;
}

void BBKeyboard::setBatteryLevel(uint8_t level) {
  this->batteryLevel = level;
  if (hid != 0)
    this->hid->setBatteryLevel(this->batteryLevel);
}

void BBKeyboard::setName(std::string deviceName) {
  this->deviceName = deviceName;
}

void BBKeyboard::setDelay(uint32_t ms) {
  this->_delay_ms = ms;
}

void BBKeyboard::set_vendor_id(uint16_t vid) {
	this->vid = vid;
}

void BBKeyboard::set_product_id(uint16_t pid) {
	this->pid = pid;
}

void BBKeyboard::set_version(uint16_t version) {
	this->version = version;
}

void BBKeyboard::sendReport(KeyReport* keys)
{
  if (this->isConnected())
  {
    this->inputKeyboard->setValue((uint8_t*)keys, sizeof(KeyReport));
    this->inputKeyboard->notify();
  }
}

void BBKeyboard::sendReport(MediaKeyReport* keys)
{
  if (this->isConnected())
  {
    this->inputMediaKeys->setValue((uint8_t*)keys, sizeof(MediaKeyReport));
    this->inputMediaKeys->notify();
  }
}

extern
const uint8_t _asciimap[128] PROGMEM;

#define SHIFT 0x80
const uint8_t _asciimap[128] =
{
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x2a,
	0x2b,
	0x28,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,
	0x00,

	0x2c,
	0x1e|SHIFT,
	0x34|SHIFT,
	0x20|SHIFT,
	0x21|SHIFT,
	0x22|SHIFT,
	0x24|SHIFT,
	0x34,
	0x26|SHIFT,
	0x27|SHIFT,
	0x25|SHIFT,
	0x2e|SHIFT,
	0x2c,
	0x2d,
	0x2e,
	0x2f,
	0x1f,
	0x14,
	0x15,
	0x16,
	0x17,
	0x18,
	0x19,
	0x1a,
	0x1b,
	0x1c,
	0x2f|SHIFT,
	0x2e|SHIFT,
	0x36,
	0x2d|SHIFT,
	0x37,
	0x38|SHIFT,
	0x1f|SHIFT,
	0x04|SHIFT,
	0x05|SHIFT,
	0x06|SHIFT,
	0x07|SHIFT,
	0x08|SHIFT,
	0x09|SHIFT,
	0x0a|SHIFT,
	0x0b|SHIFT,
	0x0c|SHIFT,
	0x0d|SHIFT,
	0x0e|SHIFT,
	0x0f|SHIFT,
	0x10|SHIFT,
	0x11|SHIFT,
	0x12|SHIFT,
	0x13|SHIFT,
	0x14|SHIFT,
	0x15|SHIFT,
	0x16|SHIFT,
	0x17|SHIFT,
	0x18|SHIFT,
	0x19|SHIFT,
	0x1a|SHIFT,
	0x1b|SHIFT,
	0x1c|SHIFT,
	0x1d|SHIFT,
	0x22,
	0x31,
	0x23,
	0x2d|SHIFT,
	0x35|SHIFT,
	0x35,
	0x04,
	0x05,
	0x06,
	0x07,
	0x08,
	0x09,
	0x0a,
	0x0b,
	0x0c,
	0x0d,
	0x0e,
	0x0f,
	0x10,
	0x11,
	0x12,
	0x13,
	0x14,
	0x15,
	0x16,
	0x17,
	0x18,
	0x19,
	0x1a,
	0x1b,
	0x1c,
	0x1d,
	0x24,
	0x25,
	0x26,
	0x2d|SHIFT,
	0
};

size_t BBKeyboard::press(uint8_t k)
{
	uint8_t i;
	if (k >= 136) {
		k = k - 136;
	} else if (k >= 128) {
		_keyReport.modifiers |= (1<<(k-128));
		k = 0;
	} else {
		k = pgm_read_byte(_asciimap + k);
		if (!k) {
			setWriteError();
			return 0;
		}
		if (k & 0x80) {
			_keyReport.modifiers |= 0x02;
			k &= 0x7F;
		}
	}

	if (_keyReport.keys[0] != k && _keyReport.keys[1] != k &&
		_keyReport.keys[2] != k && _keyReport.keys[3] != k &&
		_keyReport.keys[4] != k && _keyReport.keys[5] != k) {

		for (i=0; i<6; i++) {
			if (_keyReport.keys[i] == 0x00) {
				_keyReport.keys[i] = k;
				break;
			}
		}
		if (i == 6) {
			setWriteError();
			return 0;
		}
	}
	sendReport(&_keyReport);
	return 1;
}

size_t BBKeyboard::press(const MediaKeyReport k)
{
    uint16_t k_16 = k[1] | (k[0] << 8);
    uint16_t mediaKeyReport_16 = _mediaKeyReport[1] | (_mediaKeyReport[0] << 8);

    mediaKeyReport_16 |= k_16;
    _mediaKeyReport[0] = (uint8_t)((mediaKeyReport_16 & 0xFF00) >> 8);
    _mediaKeyReport[1] = (uint8_t)(mediaKeyReport_16 & 0x00FF);

	sendReport(&_mediaKeyReport);
	return 1;
}

size_t BBKeyboard::release(uint8_t k)
{
	uint8_t i;
	if (k >= 136) {
		k = k - 136;
	} else if (k >= 128) {
		_keyReport.modifiers &= ~(1<<(k-128));
		k = 0;
	} else {
		k = pgm_read_byte(_asciimap + k);
		if (!k) {
			return 0;
		}
		if (k & 0x80) {
			_keyReport.modifiers &= ~(0x02);
			k &= 0x7F;
		}
	}

	for (i=0; i<6; i++) {
		if (0 != k && _keyReport.keys[i] == k) {
			_keyReport.keys[i] = 0x00;
		}
	}

	sendReport(&_keyReport);
	return 1;
}

size_t BBKeyboard::release(const MediaKeyReport k)
{
    uint16_t k_16 = k[1] | (k[0] << 8);
    uint16_t mediaKeyReport_16 = _mediaKeyReport[1] | (_mediaKeyReport[0] << 8);
    mediaKeyReport_16 &= ~k_16;
    _mediaKeyReport[0] = (uint8_t)((mediaKeyReport_16 & 0xFF00) >> 8);
    _mediaKeyReport[1] = (uint8_t)(mediaKeyReport_16 & 0x00FF);

	sendReport(&_mediaKeyReport);
	return 1;
}

void BBKeyboard::releaseAll(void)
{
	_keyReport.keys[0] = 0;
	_keyReport.keys[1] = 0;
	_keyReport.keys[2] = 0;
	_keyReport.keys[3] = 0;
	_keyReport.keys[4] = 0;
	_keyReport.keys[5] = 0;
	_keyReport.modifiers = 0;
    _mediaKeyReport[0] = 0;
    _mediaKeyReport[1] = 0;
	sendReport(&_keyReport);
	sendReport(&_mediaKeyReport);
}

size_t BBKeyboard::write(uint8_t c)
{
	uint8_t p = press(c);
	release(c);
	return p;
}

size_t BBKeyboard::write(const MediaKeyReport c)
{
	uint16_t p = press(c);
	release(c);
	return p;
}

size_t BBKeyboard::write(const uint8_t *buffer, size_t size) {
	size_t n = 0;
	while (size--) {
		if (*buffer != '\r') {
			if (write(*buffer)) {
			  n++;
			} else {
			  break;
			}
		}
		buffer++;
	}
	return n;
}

void BBKeyboard::onConnect(BLEServer* pServer) {
  this->connected = true;

  BLE2902* desc = (BLE2902*)this->inputKeyboard->getDescriptorByUUID(BLEUUID((uint16_t)0x2902));
  desc->setNotifications(true);
  desc = (BLE2902*)this->inputMediaKeys->getDescriptorByUUID(BLEUUID((uint16_t)0x2902));
  desc->setNotifications(true);

  // just applied to the HID characteristics above. Some hosts subscribe

  if (this->_nusTxCccd) this->_nusTxCccd->setNotifications(true);

  portENTER_CRITICAL(&s_nusMux);
  this->_connCount++;
  this->_nusSubscribed = true;
  if (this->_nusEventCount < NUS_EVENT_MAX) this->_nusEvents[this->_nusEventCount++] = NUS_EVT_CONNECT;
  portEXIT_CRITICAL(&s_nusMux);
}

void BBKeyboard::onDisconnect(BLEServer* pServer) {
  this->connected = false;

  BLE2902* desc = (BLE2902*)this->inputKeyboard->getDescriptorByUUID(BLEUUID((uint16_t)0x2902));
  desc->setNotifications(false);
  desc = (BLE2902*)this->inputMediaKeys->getDescriptorByUUID(BLEUUID((uint16_t)0x2902));
  desc->setNotifications(false);

  // Disable NUS notifications while no client is connected
  if (this->_nusTxCccd) this->_nusTxCccd->setNotifications(false);

  advertising->start();

  portENTER_CRITICAL(&s_nusMux);
  this->_connCount--;
  if (this->_connCount < 0) this->_connCount = 0;
  this->_nusSubscribed = false;
  if (this->_nusEventCount < NUS_EVENT_MAX) this->_nusEvents[this->_nusEventCount++] = NUS_EVT_DISCONNECT;
  portEXIT_CRITICAL(&s_nusMux);
}

void BBKeyboard::onWrite(BLECharacteristic* me) {
  uint8_t* value = (uint8_t*)(me->getValue().c_str());
  (void)value;
  ESP_LOGI(LOG_TAG, "special keys: %d", *value);
}

void BBKeyboard::delay_ms(uint64_t ms) {
  uint64_t m = esp_timer_get_time();
  if(ms){
    uint64_t e = (m + (ms * 1000));
    if(m > e){
        while(esp_timer_get_time() > e) { }
    }
    else{
        while(esp_timer_get_time() < e) { }
    }
  }
}

// NUS — implementation of the stream/event API.

void BBKeyboardNusRxCallbacks::onWrite(BLECharacteristic* characteristic) {
  if (s_bbSelf) s_bbSelf->queueNusRx(characteristic->getValue().c_str(), characteristic->getValue().length());
}

void BBKeyboard::queueNusRx(const char* data, size_t len) {

  if (len > sizeof(_nusRxBuf) - 1) len = sizeof(_nusRxBuf) - 1;
  portENTER_CRITICAL(&s_nusMux);
  memcpy(_nusRxBuf, data, len);
  _nusRxBuf[len] = 0;
  _nusRxLen = (uint8_t)len;
  if (_nusEventCount < NUS_EVENT_MAX) _nusEvents[_nusEventCount++] = NUS_EVT_RX;
  portEXIT_CRITICAL(&s_nusMux);
}

void BBKeyboard::streamText(const char* s, bool newline) {

  if (!_nusTx || !_connCount || !_nusSubscribed) return;

  size_t len = strlen(s);
  size_t total = len + (newline ? 1 : 0);
  uint16_t mtu = BLEDevice::getMTU();
  size_t chunkCap = (mtu > 3) ? (mtu - 3) : 20;

  size_t off = 0;
  while (off < total) {
    uint8_t chunk[280];                       // stack buffer; MTU 247 → 244-byte payload max
    size_t cap = (total - off) < sizeof(chunk) ? (total - off) : sizeof(chunk);
    size_t n = cap < chunkCap ? cap : chunkCap;
    for (size_t i = 0; i < n; i++) {
      size_t idx = off + i;
      chunk[i] = (idx == len) ? '\n' : s[idx];
    }
    _nusTx->setValue(chunk, n);
    _nusTx->notify();
    off += n;
  }
}

void BBKeyboard::processEvents() {

  for (;;) {
    uint8_t ev;
    portENTER_CRITICAL(&s_nusMux);
    if (_nusEventCount == 0) { portEXIT_CRITICAL(&s_nusMux); break; }
    ev = _nusEvents[0];
    for (int i = 1; i < _nusEventCount; i++) _nusEvents[i-1] = _nusEvents[i];
    _nusEventCount--;
    portEXIT_CRITICAL(&s_nusMux);

    if (ev == NUS_EVT_RX && _nusRxHandler) {
      char local[sizeof(_nusRxBuf)];
      portENTER_CRITICAL(&s_nusMux);
      memcpy(local, _nusRxBuf, sizeof(_nusRxBuf));
      portEXIT_CRITICAL(&s_nusMux);
      local[sizeof(_nusRxBuf) - 1] = 0;
      _nusRxHandler(String(local));
    }

  }

  if (_nusTxCccd) {
    bool now = _nusTxCccd->getNotifications();
    if (now != _nusSubscribed) _nusSubscribed = now;
  }
}

#endif
