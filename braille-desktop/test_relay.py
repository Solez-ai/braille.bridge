import os
import sys
import tempfile
import time
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import relay as relay_mod  # noqa: E402
import protocol  # noqa: E402

class FakeSerial:
    def __init__(self, port=None, baud=115200, timeout=0.1):
        self.port = port
        self.baud = baud
        self.baudrate = baud
        self.timeout = timeout
        self.dtr = False
        self.rts = False
        self.is_open = True
        self.incoming = []
        self.written = []

    def open(self):
        self.is_open = True

    def reset_input_buffer(self):
        pass

    def flush(self):
        pass

    def read(self, n=1):
        if self.incoming:
            return self.incoming.pop(0)
        time.sleep(0.005)
        return b''

    def write(self, data):
        self.written.append(data)

    def close(self):
        self.is_open = False

def patch():
    relay_mod.serial.Serial = FakeSerial
    relay_mod.LOGS_DIR = tempfile.mkdtemp(prefix='bb_logs_')
    relay_mod.DATA_DIR = tempfile.mkdtemp(prefix='bb_data_')
    relay_mod.ASSIGN_FILE = os.path.join(relay_mod.DATA_DIR, 'assignments.json')

def test_relay_flow():
    patch()
    events = []
    mgr = relay_mod.RelayManager(lambda kind, port, payload: events.append((kind, port, payload)))
    mgr._monitor_stop.set()

    assert mgr.open_port('COM99', 115200) is True
    conn = mgr._conns['COM99']
    ser = conn['serial']

    for b in b'hello world':
        ser.incoming.append(bytes([b]))
    time.sleep(0.4)

    ser.incoming.append(b'SYSTEM:BKSP\n')
    ser.incoming.append(b'LANG:bn\n')
    ser.incoming.append(b'Invalid\n')
    time.sleep(0.4)

    assert mgr.close_port('COM99') is True
    time.sleep(0.2)

    data_joined = ''.join(str(ev[2]) for ev in events if ev[0] == 'data')
    assert 'SYSTEM:BKSP' in data_joined, 'control line must be forwarded'
    assert 'hello world' in data_joined, 'char stream must be forwarded'

    log_files = os.listdir(relay_mod.LOGS_DIR)
    assert len(log_files) == 1, log_files
    with open(os.path.join(relay_mod.LOGS_DIR, log_files[0]), encoding='utf-8') as f:
        content = f.read()
    assert 'hello world' in content, content

    assert mgr.set_assignment('Sarah', 'COM3') is True
    assert mgr.get_assignments() == {'Sarah': 'COM3'}
    assert mgr.set_assignment('Sarah', '') is True
    assert mgr.get_assignments() == {}

    now = datetime.now()
    lines = relay_mod.RelayManager._wrap([(now, c) for c in 'a b c d e f g h i j'])
    assert any('a b c d e f g h i j' == t for _, t in lines)

    print('test_relay_flow: OK')

def test_split_utf8_bangla():
    """A multi-byte Bangla character split across two reads must not corrupt."""
    patch()
    events = []
    mgr = relay_mod.RelayManager(lambda kind, port, payload: events.append((kind, port, payload)))
    mgr._monitor_stop.set()
    assert mgr.open_port('COM98', 115200) is True
    ser = mgr._conns['COM98']['serial']
    ser.incoming.append(b'\xe0\xa6')
    ser.incoming.append(b'\xac')
    time.sleep(0.3)
    assert mgr.close_port('COM98') is True
    time.sleep(0.1)
    chars = ''.join(str(ev[2]) for ev in events if ev[0] == 'data')
    assert '\u09ac' in chars, repr(chars)
    log_files = os.listdir(relay_mod.LOGS_DIR)
    assert len(log_files) == 1, log_files
    with open(os.path.join(relay_mod.LOGS_DIR, log_files[0]), encoding='utf-8') as f:
        content = f.read()
    assert '\u09ac' in content, content
    print('test_split_utf8_bangla: OK')

def test_registry_fallback():
    patch()
    events = []
    mgr = relay_mod.RelayManager(lambda kind, port, payload: events.append((kind, port, payload)))
    mgr._monitor_stop.set()

    mgr.ble.discovered.clear()
    relay_mod.list_ports.comports = lambda include_links=False: []
    relay_mod.RelayManager._registry_ports = staticmethod(lambda: ['COM6'])

    result = mgr.list_ports()
    assert result == [{'name': 'COM6', 'description': 'COM port (Windows registry)'}], result
    print('test_registry_fallback: OK')

def test_bangla_word_flow():
    patch()
    events = []
    mgr = relay_mod.RelayManager(lambda kind, port, payload: events.append((kind, port, payload)))
    mgr._monitor_stop.set()
    assert mgr.open_port('COM97', 115200) is True
    ser = mgr._conns['COM97']['serial']

    ser.incoming.append('LANG:bn\n'.encode('utf-8'))
    time.sleep(0.2)
    for ch in 'বাংলা':
        ser.incoming.append(ch.encode('utf-8'))
        time.sleep(0.05)
    ser.incoming.append(b'SYSTEM:BKSP\n')
    time.sleep(0.3)

    assert mgr.close_port('COM97') is True
    time.sleep(0.1)

    forwarded = ''.join(str(ev[2]) for ev in events if ev[0] == 'data')
    assert 'LANG:bn' in forwarded
    assert 'বাংলা' in forwarded, repr(forwarded)
    assert 'SYSTEM:BKSP' in forwarded

    log_files = os.listdir(relay_mod.LOGS_DIR)
    assert len(log_files) == 1, log_files
    with open(os.path.join(relay_mod.LOGS_DIR, log_files[0]), encoding='utf-8') as f:
        content = f.read()
    assert 'বাংলা' in content, content
    print('test_bangla_word_flow: OK')

def test_esp32_boot_preamble_suppressed():
    patch()
    events = []
    mgr = relay_mod.RelayManager(lambda kind, port, payload: events.append((kind, port, payload)))
    mgr._monitor_stop.set()
    assert mgr.open_port('COM96', 115200) is True
    ser = mgr._conns['COM96']['serial']

    boot = (
        'ets Jul 29 2019 12:21:46\r\n\r\n'
        'rst:0x1 (POWERON_RESET),boot:0x13 (SPI_FAST_FLASH_BOOT)\r\n'
        'configSPIWP:0xee\r\n'
        'clk_drv:0x00,q_drv:0x00,d_drv:0x00,cs0_drv:0x00,hd_drv:0x00,wp_drv:0x00\r\n'
        'mode:DIO, clock div:2\r\n'
        'load:0x3fff0018,len:4\r\n'
        'load:0x3fff001c,len:1044\r\n'
        'load:0x40078000,len:10124\r\n'
        'load:0x40080400,len:5856\r\n'
        'entry 0x400806ac\r\n'
    )
    mid = len(boot) // 2
    ser.incoming.append(boot[:mid].encode('utf-8'))
    ser.incoming.append(boot[mid:].encode('utf-8'))
    time.sleep(0.4)

    ser.incoming.append('SYSTEM: BrailleBridge Connected. Waiting for BLE...\n'.encode('utf-8'))
    time.sleep(0.2)
    ser.incoming.append(b'hello')
    time.sleep(0.3)

    assert mgr.close_port('COM96') is True
    time.sleep(0.1)

    forwarded = ''.join(str(ev[2]) for ev in events if ev[0] == 'data')
    assert 'ets' not in forwarded, 'boot line leaked: ' + repr(forwarded)
    assert 'rst:0x' not in forwarded, 'boot line leaked: ' + repr(forwarded)
    assert 'configSPIWP' not in forwarded, 'boot line leaked: ' + repr(forwarded)
    assert 'entry 0x' not in forwarded, 'boot line leaked: ' + repr(forwarded)
    assert 'SYSTEM: BrailleBridge Connected' in forwarded
    assert 'hello' in forwarded, 'post-boot chars must flow: ' + repr(forwarded)

    log_files = os.listdir(relay_mod.LOGS_DIR)
    assert len(log_files) == 1, log_files
    with open(os.path.join(relay_mod.LOGS_DIR, log_files[0]), encoding='utf-8') as f:
        content = f.read()
    assert 'hello' in content, content
    assert 'ets' not in content and 'configSPIWP' not in content, content
    print('test_esp32_boot_preamble_suppressed: OK')

def test_boot_partial_chunk_suppressed():
    patch()
    events = []
    mgr = relay_mod.RelayManager(lambda kind, port, payload: events.append((kind, port, payload)))
    mgr._monitor_stop.set()
    assert mgr.open_port('COM95', 115200) is True
    ser = mgr._conns['COM95']['serial']

    ser.incoming.append(b'ets Jul 29 2')
    ser.incoming.append(b'019 12:21:46\r\nrst:0x1\r\n')
    time.sleep(0.3)
    ser.incoming.append(b'SYSTEM: BrailleBridge Connected\n')
    time.sleep(0.2)
    ser.incoming.append(b'ok')
    time.sleep(0.3)

    assert mgr.close_port('COM95') is True
    time.sleep(0.1)

    forwarded = ''.join(str(ev[2]) for ev in events if ev[0] == 'data')
    assert 'ets' not in forwarded, repr(forwarded)
    assert 'rst:0x' not in forwarded, repr(forwarded)
    assert 'SYSTEM: BrailleBridge Connected' in forwarded
    assert 'ok' in forwarded, 'post-boot chars must flow: ' + repr(forwarded)
    print('test_boot_partial_chunk_suppressed: OK')

def test_close_port_idempotent():
    patch()
    events = []
    mgr = relay_mod.RelayManager(lambda kind, port, payload: events.append((kind, port, payload)))
    mgr._monitor_stop.set()
    assert mgr.close_port('never_opened') is True
    print('test_close_port_idempotent: OK')

def test_smart_formatter_conditional_blocks():
    now = datetime.now()
    raw_println_chars = []
    for ch in "hello world":
        raw_println_chars.append((now, ch))
        raw_println_chars.append((now, '\n'))
    blocks = relay_mod.SmartFormatter.format_blocks(raw_println_chars)
    assert len(blocks) == 1
    assert blocks[0]['text'] == 'hello world', blocks

    doc_text = (
        "My Science Notes\n\n"
        "Chapter 1 Forces and Motion\n\n"
        "What is velocity? Answer: Velocity is speed in a given direction. "
        "12 + 15 = 27. Remember: Always include units!\n\n"
        "- First law of motion\n\n"
        "1. Measure distance"
    )
    doc_chars = [(now, c) for c in doc_text]
    doc_blocks = relay_mod.SmartFormatter.format_blocks(doc_chars)
    types = [b['type'] for b in doc_blocks]
    assert 'title' in types, types
    assert 'heading' in types, types
    assert 'question' in types, types
    assert 'answer' in types, types
    assert 'math' in types, types
    assert 'callout' in types, types
    assert 'bullet' in types, types
    assert 'numbered' in types, types
    print('test_smart_formatter_conditional_blocks: OK')


def test_ble_device_name_aliasing_and_sorting():
    """Original unit flashed as 'BraileBrdge2' (or 'BrailleBridge' / HID 0x1812)
    must be detected as a BrailleBridge unit and displayed as 'BrailleBridge 1',
    while test units 'BrailleBridge 2' and 'BrailleBridge 3' keep their exact names."""
    assert relay_mod.is_braille_ble_device('BraileBrdge2') is True
    assert relay_mod.is_braille_ble_device('BrailleBridge 2') is True
    assert relay_mod.is_braille_ble_device('BrailleBridge 3') is True

    # Original unit variants -> 'BrailleBridge 1'
    assert relay_mod.normalize_ble_device_name('BraileBrdge2') == 'BrailleBridge 1'
    assert relay_mod.normalize_ble_device_name('BraileBrdge 2') == 'BrailleBridge 1'
    assert relay_mod.normalize_ble_device_name('BraileBridge2') == 'BrailleBridge 1'
    assert relay_mod.normalize_ble_device_name('BrailleBridge2') == 'BrailleBridge 1'
    assert relay_mod.normalize_ble_device_name('BrailleBridge') == 'BrailleBridge 1'
    assert relay_mod.normalize_ble_device_name(
        'BrailleBridge 2', ['00001812-0000-1000-8000-00805f9b34fb']
    ) == 'BrailleBridge 1'

    # Test Units 2 & 3 -> unchanged
    assert relay_mod.normalize_ble_device_name(
        'BrailleBridge 2', ['6e400001-b5a3-f393-e0a9-e50e24dcca9e']
    ) == 'BrailleBridge 2'
    assert relay_mod.normalize_ble_device_name('BrailleBridge 2') == 'BrailleBridge 2'
    assert relay_mod.normalize_ble_device_name('BrailleBridge 3') == 'BrailleBridge 3'

    # Sorting order: 1 -> 2 -> 3
    unsorted = [
        {'display_name': 'BrailleBridge 3', 'is_braille': True, 'address': 'CC'},
        {'display_name': 'BrailleBridge 1', 'is_braille': True, 'address': 'AA'},
        {'display_name': 'BrailleBridge 2', 'is_braille': True, 'address': 'BB'},
    ]
    ordered = [d['display_name'] for d in sorted(unsorted, key=relay_mod._ble_device_sort_key)]
    assert ordered == ['BrailleBridge 1', 'BrailleBridge 2', 'BrailleBridge 3'], ordered
    print('test_ble_device_name_aliasing_and_sorting: OK')


def test_language_command_written_to_serial():
    """The app's language toggle must reach the device as a LANG control line."""
    patch()
    events = []
    mgr = relay_mod.RelayManager(lambda kind, port, payload: events.append((kind, port, payload)))
    mgr._monitor_stop.set()
    assert mgr.open_port('COM93', 115200) is True
    ser = mgr._conns['COM93']['serial']
    ser.written.clear()

    assert mgr.send_command(protocol.language_command(True)) == 1
    assert b'LANG:bn\n' in ser.written, ser.written

    ser.written.clear()
    assert mgr.send_command(protocol.language_command(False)) == 1
    assert b'LANG:en\n' in ser.written, ser.written

    mgr.close_port('COM93')
    assert protocol.language_command(True) == 'LANG:bn'
    assert protocol.language_command(False) == 'LANG:en'
    print('test_language_command_written_to_serial: OK')


def test_fast_burst_not_dropped():
    """Long un-terminated bursts (fast typing) must reach the UI intact;
    a stray length cap used to discard anything longer than 8 characters."""
    patch()
    events = []
    mgr = relay_mod.RelayManager(lambda kind, port, payload: events.append((kind, port, payload)))
    mgr._monitor_stop.set()
    assert mgr.open_port('COM92', 115200) is True
    ser = mgr._conns['COM92']['serial']

    burst = 'abcdefghijklmnopqrst'
    ser.incoming.append(burst.encode('utf-8'))
    time.sleep(0.4)
    mgr.close_port('COM92')
    time.sleep(0.1)

    forwarded = ''.join(str(ev[2]) for ev in events if ev[0] == 'data')
    assert burst in forwarded, 'burst dropped: ' + repr(forwarded)
    print('test_fast_burst_not_dropped: OK')


if __name__ == '__main__':
    test_relay_flow()
    test_split_utf8_bangla()
    test_bangla_word_flow()
    test_registry_fallback()
    test_esp32_boot_preamble_suppressed()
    test_boot_partial_chunk_suppressed()
    test_close_port_idempotent()
    test_smart_formatter_conditional_blocks()
    test_ble_device_name_aliasing_and_sorting()
    test_language_command_written_to_serial()
    test_fast_burst_not_dropped()
    print('ALL RELAY TESTS PASSED')
