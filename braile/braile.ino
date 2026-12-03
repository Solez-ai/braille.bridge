// BLE HID + Nordic UART Service (NUS) + 115200 baud USB Serial,

#include <Arduino.h>
#include "BBKeyboard.h"

#define DOT_1 14
#define DOT_2 12
#define DOT_3 13
#define DOT_4 27
#define DOT_5 26
#define DOT_6 25
#define SPACE 33
#define SHIFT 32

struct BrailleEntry {
  uint8_t chord;
  const char* english;
  const char* bangla;
};

const BrailleEntry brailleDict[] = {

{ 0b000001, "a", "অ" },
{ 0b000011, "b", "ব" },
{ 0b001001, "c", "চ" },
{ 0b011001, "d", "দ" },
{ 0b010001, "e", "এ" },
{ 0b001011, "f", nullptr },
{ 0b011011, "g", "গ" },
{ 0b010011, "h", "হ" },
{ 0b001000, nullptr, "্" },
{ 0b011010, "j", "জ" },
{ 0b000101, "k", "ক" },
{ 0b000111, "l", "ল" },
{ 0b001101, "m", "ম" },
{ 0b011101, "n", "ন" },
{ 0b010101, "o", "ও" },
{ 0b001111, "p", "প" },
{ 0b011111, "q", "ক্ষ" },
{ 0b010111, "r", "র" },
{ 0b001100, nullptr, "ঐ" },
{ 0b011100, nullptr, "আ" },
{ 0b100101, "u", "উ" },
{ 0b100111, "v", "ৱ" },
{ 0b111010, "w", nullptr },
{ 0b101101, "x", "য" },
{ 0b111101, "y", "য" },
{ 0b110101, "z", "ড়" },

{ 0b001010, "i", "ই" },
{ 0b010010, nullptr, "ঞ" },
{ 0b001110, "s", "স" },
{ 0b111111, nullptr, "ঢ" },
{ 0b100001, nullptr, "ছ" },
{ 0b100011, nullptr, "ঘ" },
{ 0b011000, nullptr, "ভ" },
{ 0b111001, nullptr, "থ" },
{ 0b110110, nullptr, "ঠ" },
{ 0b101010, nullptr, "ঔ" },
{ 0b010110, nullptr, "ফ" },
{ 0b110100, nullptr, "ঝ" },
{ 0b101011, nullptr, "ড" },
{ 0b010100, nullptr, "ঈ" },

{ 0b011110, "t", "ত" },
{ 0b101000, nullptr, "খ" },
{ 0b101100, nullptr, "ঙ" },
{ 0b111110, nullptr, "ট" },
{ 0b101110, nullptr, "ধ" },
{ 0b111100, nullptr, "ণ" },
{ 0b110011, nullptr, "ঊ" },
{ 0b101111, nullptr, "ষ" },
{ 0b110001, nullptr, "শ" },
{ 0b110000, nullptr, "ং" },

{ 0b010000, nullptr, "ঁ" },

{ 0b100110, nullptr, "ি" },
{ 0b110010, nullptr, "ূ" },
{ 0b100010, nullptr, "স" },
};

const char* numberMap[] = { "1", "2", "3", "4", "5", "6", "7", "8", "9", "0" };

const uint8_t numberChords[] = {
  0b000001,
  0b000011,
  0b001001,
  0b011001,
  0b010001,
  0b001011,
  0b011011,
  0b010011,
  0b001010,
  0b011010,
};

struct ShiftSymbol {
  uint8_t chord;
  const char* symbol;
};

const ShiftSymbol shiftSymbols[] = {
  { 0b010110, "+" },
  { 0b100100, "-" },
  { 0b100110, "×" },
  { 0b110110, "=" },
  { 0b001100, "÷" },
  { 0b000010, "," },
  { 0b000110, ";" },
  { 0b010010, ":" },
  { 0b110010, "." },
};

struct BanglaShiftEntry {
  uint8_t chord;
  const char* kar;
};

const BanglaShiftEntry banglaShiftMap[] = {
  { 0b000001, nullptr },
  { 0b011100, "া" },
  { 0b001010, "ি" },
  { 0b010100, "ী" },
  { 0b100101, "ু" },
  { 0b110011, "ূ" },
  { 0b010001, "ে" },
  { 0b001100, "ৈ" },
  { 0b010101, "ো" },
  { 0b101010, "ৌ" },
};

extern bool isBangla;
void sendChar(const char* c);
void sendBackspace();
void processChord(int chord);

BBKeyboard bleKeyboard("BrailleBridge");

// Send to both outputs: USB Serial and BLE NUS.
void streamOut(const char* s, bool newline) {
  Serial.print(s);
  if (newline) Serial.println();
  bleKeyboard.streamText(s, newline);
}

extern unsigned long debounceMs;
extern unsigned long chordWindowMs;
const unsigned long DEFAULT_DEBOUNCE_MS = 15;
const unsigned long DEFAULT_WINDOW_MS = 0;

// Control lines arriving from host over BLE NUS RX or USB Serial.
void onNusControl(const String& value) {
  String v = value; v.trim();
  if (v == "SYSTEM:START") { streamOut(isBangla ? "LANG:bn" : "LANG:en", true); }
  else if (v == "LANG:en") { isBangla = false; streamOut("LANG:en", true); }
  else if (v == "LANG:bn") { isBangla = true;  streamOut("LANG:bn", true); }
  else if (v.startsWith("DEBOUNCE:")) {
    long ms = v.substring(9).toInt();
    if (ms < 5) ms = 5;
    if (ms > 50) ms = 50;
    debounceMs = (unsigned long)ms;
    String msg = "SYSTEM:DEBOUNCE=" + String(debounceMs);
    streamOut(msg.c_str(), true);
  }
  else if (v.startsWith("WINDOW:")) {
    long ms = v.substring(7).toInt();
    if (ms <= 0) ms = 0;
    else if (ms < 50) ms = 50;
    else if (ms > 300) ms = 300;
    chordWindowMs = (unsigned long)ms;
    String msg = "SYSTEM:WINDOW=" + String(chordWindowMs);
    streamOut(msg.c_str(), true);
  }
  else if (v == "RESET_TIMING") {
    debounceMs = DEFAULT_DEBOUNCE_MS;
    chordWindowMs = DEFAULT_WINDOW_MS;
    streamOut("SYSTEM:TIMING_DEFAULT", true);
  }
  else { streamOut("Invalid", true); }
}

bool isBangla = false;
bool shiftActive = false;

enum CapsMode { CAPS_OFF, CAPS_ONCE, CAPS_LOCK };
CapsMode capsMode = CAPS_OFF;

unsigned long debounceMs = DEFAULT_DEBOUNCE_MS;
unsigned long chordWindowMs = DEFAULT_WINDOW_MS;

enum { P_D1, P_D2, P_D3, P_D4, P_D5, P_D6, P_SPACE, P_SHIFT, PIN_COUNT };

struct PinFilter {
  uint8_t pin;
  bool raw;
  bool stable;
  unsigned long lastChange;
};

PinFilter filters[PIN_COUNT] = {
  { DOT_1, false, false, 0 }, { DOT_2, false, false, 0 },
  { DOT_3, false, false, 0 }, { DOT_4, false, false, 0 },
  { DOT_5, false, false, 0 }, { DOT_6, false, false, 0 },
  { SPACE, false, false, 0 }, { SHIFT, false, false, 0 },
};

// Read one pin's filtered pressed-state. Call every loop iteration.
bool pressed(uint8_t idx) {
  PinFilter& f = filters[idx];
  bool now = digitalRead(f.pin) == LOW;
  unsigned long t = millis();
  if (now != f.raw) {
    f.raw = now;
    f.lastChange = t;
  } else if (f.stable != f.raw && (t - f.lastChange) >= debounceMs) {
    f.stable = f.raw;
  }
  return f.stable;
}

bool dotPressed(uint8_t idx) { return pressed(idx); }

bool chordActive = false;
int currentChord = 0;
unsigned long pressStartTime = 0;
unsigned long lastChordChange = 0;
bool chordCommitted = false;
const unsigned long CHORD_HOLD_MAX_MS = 5000;
const unsigned long LANG_HOLD_MS = 500;   // hold dots 4+5+6 this long to switch language

bool shiftWasDown = false;
bool shiftTapUsed = false;
unsigned long shiftDownTime = 0;
unsigned long lastBackspaceMs = 0;
const unsigned long SHIFT_TAP_MAX_MS = 1500;
const unsigned long SHIFT_TAP_MIN_MS = 25;
const unsigned long SHIFT_BKSP_COOLDOWN_MS = 100;

bool spaceWasDown = false;

const char* lookupChord(int chord, bool bangla) {
  for (unsigned int i = 0; i < sizeof(brailleDict) / sizeof(brailleDict[0]); i++) {
    if (brailleDict[i].chord == chord) {
      if (bangla && brailleDict[i].bangla != nullptr) return brailleDict[i].bangla;
      if (!bangla && brailleDict[i].english != nullptr) return brailleDict[i].english;
      return nullptr;
    }
  }
  return nullptr;
}

void setup() {
  Serial.begin(115200);

  pinMode(DOT_1, INPUT_PULLUP);
  pinMode(DOT_2, INPUT_PULLUP);
  pinMode(DOT_3, INPUT_PULLUP);
  pinMode(DOT_4, INPUT_PULLUP);
  pinMode(DOT_5, INPUT_PULLUP);
  pinMode(DOT_6, INPUT_PULLUP);
  pinMode(SPACE, INPUT_PULLUP);
  pinMode(SHIFT, INPUT_PULLUP);

  bleKeyboard.begin();
  bleKeyboard.setNusRxHandler(onNusControl);
  Serial.println("SYSTEM: BrailleBridge Connected. Waiting for BLE...");
}

void loop() {
  bleKeyboard.processEvents();

  static String serialRxBuf = "";
  while (Serial.available() > 0) {
    char c = (char)Serial.read();
    if (c == '\n' || c == '\r') {
      if (serialRxBuf.length() > 0) {
        onNusControl(serialRxBuf);
        serialRxBuf = "";
      }
    } else if (serialRxBuf.length() < 48) {
      serialRxBuf += c;
    }
  }

  bool d1 = dotPressed(P_D1);
  bool d2 = dotPressed(P_D2);
  bool d3 = dotPressed(P_D3);
  bool d4 = dotPressed(P_D4);
  bool d5 = dotPressed(P_D5);
  bool d6 = dotPressed(P_D6);
  bool sp = pressed(P_SPACE);
  bool sh = pressed(P_SHIFT);

  shiftActive = sh;
  bool anyDot = d1 || d2 || d3 || d4 || d5 || d6;

  if (sh) {
    if (!shiftWasDown) {
      shiftWasDown = true;

      shiftTapUsed = (millis() - lastBackspaceMs) < SHIFT_BKSP_COOLDOWN_MS;
      shiftDownTime = millis();
    }
  } else if (shiftWasDown) {
    shiftWasDown = false;
    bool dotsHeld = d1 || d2 || d3 || d4 || d5 || d6;
    unsigned long held = millis() - shiftDownTime;
    if (!shiftTapUsed && !dotsHeld && held >= SHIFT_TAP_MIN_MS && held <= SHIFT_TAP_MAX_MS) {
      sendBackspace();
      lastBackspaceMs = millis();
    }
    shiftTapUsed = false;
  }

  if (sp) {
    if (!spaceWasDown && !anyDot) {
      if (sh) shiftTapUsed = true;
      if (capsMode == CAPS_ONCE) capsMode = CAPS_OFF;
      sendChar(" ");
      spaceWasDown = true;
      return;
    }
  } else {
    spaceWasDown = false;
  }

  if (anyDot) {
    if (shiftWasDown) shiftTapUsed = true;
    if (!chordActive) {
      chordActive = true;
      chordCommitted = false;
      pressStartTime = millis();
      lastChordChange = pressStartTime;
      currentChord = 0;
    }

    int newChord = currentChord;
    if (d1) newChord |= (1 << 0);
    if (d2) newChord |= (1 << 1);
    if (d3) newChord |= (1 << 2);
    if (d4) newChord |= (1 << 3);
    if (d5) newChord |= (1 << 4);
    if (d6) newChord |= (1 << 5);
    if (newChord != currentChord) {
      currentChord = newChord;
      lastChordChange = millis();
    }
  }

  // Language toggle: dots 4+5+6 (and nothing else) held for LANG_HOLD_MS.
  // Latched until all three are released, so holding the chord longer cannot
  // toggle back and forth, and swallowed on release (no phantom character).
  static unsigned long langHoldStart = 0;
  static bool langLatched = false;
  if (!d4 && !d5 && !d6) langLatched = false;   // released: arm the next toggle
  bool langCombo = d4 && d5 && d6 && !d1 && !d2 && !d3;
  if (langCombo) { if (langHoldStart == 0) langHoldStart = millis(); }
  else langHoldStart = 0;

  if (chordActive) {
    unsigned long elapsed = millis() - pressStartTime;
    bool allReleased = !anyDot;

    if (langCombo && !langLatched && langHoldStart != 0 &&
        (millis() - langHoldStart) >= LANG_HOLD_MS) {
      langLatched = true;
      langHoldStart = 0;
      isBangla = !isBangla;
      if (shiftActive) shiftTapUsed = true;
      // Keep the chord open but committed: releasing it must not type anything,
      // and the stuck-key safety must not decode it either.
      chordCommitted = true;
      currentChord = 0b111000;
      streamOut(isBangla ? "LANG:bn" : "LANG:en", true);
    }

    if (allReleased) {

      // if timed window or stuck-key safety already decoded it while held).
      if (shiftActive) shiftTapUsed = true;
      if (!chordCommitted) processChord(currentChord);
      chordActive = false;
      currentChord = 0;
    } else if (!chordCommitted &&
               chordWindowMs > 0 &&
               currentChord != 0b111000 &&
               elapsed >= chordWindowMs) {
      // Optional fixed chord window (disabled when chordWindowMs == 0)
      if (shiftActive) shiftTapUsed = true;
      processChord(currentChord);
      chordCommitted = true;
    } else if (!chordCommitted &&
               currentChord != 0b111000 &&
               (millis() - lastChordChange) > CHORD_HOLD_MAX_MS) {

      if (shiftActive) shiftTapUsed = true;
      processChord(currentChord);
      chordCommitted = true;
    }
  }
}

void sendBackspace() {
  if (bleKeyboard.isConnected()) {
    bleKeyboard.press(KEY_BACKSPACE);
    delay(8);
    bleKeyboard.releaseAll();
  }
  streamOut("SYSTEM:BKSP", true);
}

void sendChar(const char* c) {

  bool isAscii = true;
  for (const char* p = c; *p; p++) {
    if ((unsigned char)*p >= 0x80) { isAscii = false; break; }
  }
  if (bleKeyboard.isConnected() && isAscii) {
    bleKeyboard.print(c);
  }
  streamOut(c, false);
}

void processChord(int chord) {

  if (chord == 0b100000 && !shiftActive) {
    if (capsMode == CAPS_OFF) {
      capsMode = CAPS_ONCE;
      streamOut("SYSTEM:CAP_ONCE", true);
    } else if (capsMode == CAPS_ONCE) {
      capsMode = CAPS_LOCK;
      streamOut("SYSTEM:CAP_LOCK", true);
    } else {
      capsMode = CAPS_OFF;
      streamOut("SYSTEM:CAP_OFF", true);
    }
    return;
  }

  if (shiftActive) {

    for (int i = 0; i < 10; i++) {
      if (chord == numberChords[i]) {
        sendChar(numberMap[i]);
        return;
      }
    }

    for (unsigned int i = 0; i < sizeof(shiftSymbols) / sizeof(shiftSymbols[0]); i++) {
      if (chord == shiftSymbols[i].chord) {
        sendChar(shiftSymbols[i].symbol);
        return;
      }
    }

    if (!isBangla) {
      const char* ch = lookupChord(chord, false);
      if (ch != nullptr && ch[0] >= 'a' && ch[0] <= 'z') {
        char upper[2] = { (char)(ch[0] - 32), '\0' };
        sendChar(upper);
        return;
      }
    }

    else {
      for (unsigned int i = 0; i < sizeof(banglaShiftMap) / sizeof(banglaShiftMap[0]); i++) {
        if (banglaShiftMap[i].chord == chord) {
          if (banglaShiftMap[i].kar != nullptr) {
            sendChar(banglaShiftMap[i].kar);
            return;
          }
          break;
        }
      }

      const char* ch = lookupChord(chord, true);
      if (ch != nullptr) {
        sendChar(ch);
        return;
      }
    }

    return;
  }

  const char* result = lookupChord(chord, isBangla);
  if (result != nullptr) {

    if (!isBangla && capsMode != CAPS_OFF && result[0] >= 'a' && result[0] <= 'z') {
      char upper[2] = { (char)(result[0] - 32), '\0' };
      sendChar(upper);
      if (capsMode == CAPS_ONCE) {
        capsMode = CAPS_OFF;
      }
      return;
    }

    sendChar(result);

    if (capsMode == CAPS_ONCE) {
      capsMode = CAPS_OFF;
    }
  }
}
