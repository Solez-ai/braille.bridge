# Survey Explorer 1 — Verified Inventory & Analysis

**Agent**: `teamwork_preview_explorer_survey_1`  
**Timestamp**: `2026-11-30T11:45:00Z`  
**Scope**: `c:\Projects\braile_bridge\website\`, `light_*.png` Desktop Suite screenshots, and `c:\Projects\braile_bridge\` root codebase/firmware/desktop/PCB.

---

## 1. Website Brand System, Assets & Verified Claims (`c:\Projects\braile_bridge\website\`)

### 1.1 Brand Colors, CSS Tokens & Typography (`website\style.css`, `website\index.html`)
Source: `c:\Projects\braile_bridge\website\style.css:13-104`, `c:\Projects\braile_bridge\website\index.html:39-40`.

| Token | Hex / Value | Role |
|---|---|---|
| `--midnight` | `#001242` | Midnight Navy primary (`meta theme-color`, primary buttons, headers) |
| `--navy-deep` | `#000B29` | Deep Navy (`style.css:17`) |
| `--navy-mid` | `#0A2463` | Mid Navy (`style.css:18`) |
| `--navy-ice` | `#AFC4FA` | Ice Blue accent (`style.css:19`) |
| `--navy-tint` | `#EDF1FA` | Light Navy tint (`style.css:20`) |
| `--canvas` | `#FAF6F0` | Warm Cream canvas background (`style.css:25`) |
| `--cream-deep` | `#F3ECE1` | Deeper Cream surface (`style.css:26`) |
| `--white` | `#FFFDF9` | Warm White paper/card surface (`style.css:27`) |
| `--orange` | `#FF7315` | Bridge Orange accent (`style.css:14`) |
| `--jet` | `#111111` | Body text ink (`style.css:22`) |
| `--slate` | `#64748B` | Muted slate (`style.css:24`) |
| `--sans` | `'Poppins', -apple-system, BlinkMacSystemFont, sans-serif` | UI/controls (`style.css:32`) |
| `--serif` | `'Noto Serif', Georgia, serif` | Headings `h1–h4`, `.hero-title`, `.section-title`, `.mission-quote` (`style.css:33,68-75`) |
| `--paragraph` | `'Garet W05 Regular', 'Garet', 'Poppins', sans-serif` | Body paragraphs (`style.css:34,77-83`) |
| `--bangla` | `'Noto Sans Bengali', 'Poppins', sans-serif` | Bengali script (`style.css:35`) |

### 1.2 Official BrailleBridge Logos (`website\assets\logo\`)
All 11 files verified via Pillow (`PIL.Image`) and visual inspection:

| Filename | Format | Dimensions | Mode | Size (bytes) | Visual / Variant Notes |
|---|---|---|---|---:|---|
| `logo-braille.png` | PNG | `800×257` | RGBA | 79,293 | `b` + 6-dot Braille cells spelling `BRIDGE` in `#FF7315` & `#001242` on transparent bg |
| `logo-braille-on-orange.png` | PNG | `800×257` | RGBA | 73,842 | White/outline `b` + `#001242` / white dots for orange bg (`index.html:356`) |
| `logo-braille-orange.png` | PNG | `800×800` | RGB | 45,844 | Square `#FF7315` background tile with white & `#001242` Braille `b BRIDGE` lockup |
| `logo-wordmark.png` | PNG | `800×240` | RGBA | 51,254 | `#001242` `b` + `#FF7315` dot & `bridge` (`b°bridge`) on transparent bg (`index.html:213`) |
| `logo-wordmark-on-orange.png` | PNG | `800×241` | RGBA | 47,640 | Wordmark variant for orange backgrounds |
| `logo-wordmark-orange.png` | PNG | `800×800` | RGB | 29,991 | Square `#FF7315` background tile with wordmark |
| `logo-mark.png` | PNG | `478×485` | RGBA | 25,608 | Standalone `#001242` `b` + `#FF7315` dot icon (`b°`) on transparent bg (`index.html:2082`) |
| `logo-mark-orange.png` | PNG | `800×800` | RGB | 21,143 | Square `#FF7315` background tile with `b°` mark |
| `apple-touch-icon.png` | PNG | `180×180` | RGBA | 6,796 | Apple touch icon (`index.html:36`) |
| `favicon-64.png` | PNG | `64×64` | RGBA | 2,065 | Favicon 64px (`index.html:35`) |
| `favicon-32.png` | PNG | `32×32` | RGBA | 977 | Favicon 32px (`index.html:34`) |

### 1.3 BB1 Product Photos & Renders (`website\assets\images\` & `FIXED\`)
9 transparent-background PNGs in `website\assets\images\` and 9 high-res JPEG equivalents in `website\assets\images\FIXED\`:

| Filename | PNG (`assets\images\`) | High-Res JPEG (`assets\images\FIXED\`) | Subject (verified via `index.html:280,454-505,1014-1021,1835` & `hero-device.png`) |
|---|---|---|---|
| `hero-device` | `1600×755` RGBA (1.77 MB) | `2966×1408` RGB (2.56 MB) | Black matte wedge BB1 unit with 8 white sculpted Braille dot + Space/Shift keycaps |
| `device-top-refined` | `1400×651` RGBA (1.48 MB) | `3018×1408` RGB (2.88 MB) | Top-down tactile keycap layout (6 raised dot keys + Space & Shift) |
| `shot-01-front-switches` | `1400×532` RGBA (996 KB) | `3204×1312` RGB (2.26 MB) | Front elevation showing Outemu Red linear mechanical switches |
| `shot-02-angle-wedge` | `1400×921` RGBA (1.27 MB) | `2530×1664` RGB (1.93 MB) | Angled FDM 3D-printed wedge chassis (`7.1°` typing slope) |
| `shot-04-iso-switches` | `1400×934` RGBA (1.46 MB) | `2526×1664` RGB (2.28 MB) | Isometric close-up of 8-switch matrix |
| `shot-06-hinge-back` | `1400×545` RGBA (1.02 MB) | `3202×1312` RGB (2.25 MB) | Rear barrel hinge & power switch cutout |
| `shot-08-top-switches` | `1400×637` RGBA (1.65 MB) | `3020×1408` RGB (3.16 MB) | Top view of 6 Braille dot switches + 2 thumb keys |
| `shot-09-bottom-bay` | `1400×700` RGBA (1.81 MB) | `2898×1440` RGB (3.17 MB) | Underside snap-fit `4×AA` battery/service bay |
| `shot-10-side-profile` | `1400×1101` RGBA (1.73 MB) | `2304×1844` RGB (2.29 MB) | Side profile showing wedge slope & USB-C port |

### 1.4 BB1 Wiring Board v4 2D/3D Renders (`website\assets\pcb\`)
Source: `website\assets\pcb\`, `website\pcb-viewer.js:4-25`, `website\index.html:1122-1242`.

| Filename | Format | Dimensions / Size | Subject |
|---|---|---|---|
| `view_iso_3d.png` | PNG | `1376×1040` RGBA (187 KB) | KiCad 3D raytraced isometric render (`J2/J4`, `J1`, `J3`, `J5`, `JP1`, `D1/D2`) |
| `view_top_3d.png` | PNG | `1376×1040` RGBA (80 KB) | KiCad 3D raytraced top view (`F.Cu` silkscreen, `J5`, `JP1`, `D1/D2`) |
| `view_bottom_3d.png` | PNG | `1376×1040` RGBA (66 KB) | KiCad 3D raytraced bottom view (`B.Cu`, `1.00 mm` rails, 27 GND stitching vias) |
| `view_esp32_3d.png` | PNG | `1376×1040` RGBA (333 KB) | KiCad 3D render with translucent blue 38-pin ESP32 DevKit + orange Pololu S9V11F5 module on `J5` |
| `view_top_2d.png` | PNG | `2000×1754` RGB (883 KB) | High-res 2D composite (`F.Cu` red, `B.Cu` blue, purple pads/vias, silkscreen + legend) |
| `pcb_2d_kicad.svg` | SVG | 421,795 bytes | Interactive 2D KiCad all-layers vector |
| `layer_f_cu.svg` | SVG | 112,948 bytes | Top copper layer (`F.Cu`) |
| `layer_b_cu.svg` | SVG | 111,424 bytes | Bottom copper layer (`B.Cu`) |
| `layer_silk.svg` | SVG | 213,595 bytes | Silkscreen + `Edge.Cuts` outline |
| `bb1_wiring_board_v4.svg` | SVG | 535,916 bytes | Full KiCad 10 electrical schematic |

### 1.5 Field Validation Assets (`website\newsection\BERDO\` & `website\newsection\DU\`)
Source: `website\index.html:670-998`, `website\llms.txt:36-38`.

**BERDO (`website\newsection\BERDO\`)**:
- Organization: **Blind Education and Rehabilitation Development Organization (BERDO)**, est. 17 July 1991, Rupnagar, Mirpur, Dhaka (`https://berdo-bd.org/`).
- Founder & Executive Director: **Md. Saidul Huq** (lost eyesight at age 6; BA & MA in Philosophy from University of Dhaka). Honors listed on site: **2026 Independence Award (Swadhinata Puruskar)**, **2023 Ekushey Padak**, Rotary International (1994), Ashoka Fellow (1995), CBI Award (2001), World Bank McNamara Fellow (2001), BABISAS (2022).
- Published BERDO organizational figures cited (`index.html:704-731`, explicitly noted as *"BERDO’s published figures across reporting periods (not independently audited totals)"*): `15,118` students reached with Braille books (by 2025), `1,548` Braille books produced during 2025, `2,012` people trained (~700 students, 1,312 youths), `400` persons with disabilities supported into jobs, `40` community groups across 5 districts, `361` library beneficiaries (`7` printers + `1` press).
- Showcase video: `https://youtu.be/4cl6KOXK6Is`
- Logos in `website\newsection\BERDO\`:
  - `berdo-new-logo-Z-1.png` (`436×100` RGBA PNG) — Official BERDO logo
  - `একুশে_পদক.png` (`381×435` RGBA PNG) — Ekushey Padak medal
  - `world-bank-logo.png` (`1080×1080` P PNG) — World Bank logo
  - `CBI_logo_DEF_RGB.png` (`400×200` RGBA PNG) — CBI logo
  - `Ashoka_logo.svg.webp` (`330×291` RGBA WEBP) — Ashoka logo
  - `pngwing.com.png` (`832×837` RGBA PNG) — Rotary International emblem
- Field photos in `website\newsection\BERDO\MY PICS\`:
  - `{A1BDCE99-11C5-469B-898C-038332B79CE4}.png` (**Note: actual format is JPEG despite `.png` extension**, `1600×917` RGB) — Samin Yeasar at BERDO beside the Swadhinata Padak 2026 banner honoring Md. Saidul Huq.
  - `8801716016562_s_whatsapp_net-AC00EDF1D2231C2ED27F3FFE1C5482B4.jpg` (`938×720` JPEG) — Md. Saidul Huq testing physical BrailleBridge unit with students at BERDO.
  - `8801716016562_s_whatsapp_net-AC654419D6FC5E6EE1720FC7984E0BA5.jpg` (`982×720` JPEG) — Hands typing six-dot Braille chording on BrailleBridge at BERDO.
  - `8801716016562_s_whatsapp_net-AC3B8B060C6830059D7BAA385D309341.jpg` (`1073×1633` JPEG, portrait) — Md. Saidul Huq and Samin Yeasar with BrailleBridge at BERDO.

**Dhaka University & Sightsavers (`website\newsection\DU\`)**:
- Facility: **Resource Centre for the Visually Impaired Students**, inside **Dhaka University Central Library** (Kazi Nazrul Islam Ave, Dhaka), established **2007**, jointly sponsored by **Dhaka University Library & Sightsavers**.
- Testing summary (`index.html:871-929`): Side-by-side comparison against mechanical Perkins Braillers, live English + Bharati Bangla chording trials with visually impaired readers, silent Outemu Red switches + live laptop feed.
- Showcase video: `https://youtu.be/cBVkKMnPTk8`
- Logos & Photos in `website\newsection\DU\`:
  - `du-logo.webp` (`808×1024` RGBA WEBP) — University of Dhaka crest
  - `sightsavers-logo.png` (`800×195` RGBA PNG) — Sightsavers logo
  - `du-photo-1-plaque.png` (`958×720` RGBA PNG) — Samin Yeasar beside Resource Centre plaque ("JOINTLY SPONSORED BY Dhaka University Library & Sightsavers")
  - `du-photo-2-brailler.png` (`1024×624` RGBA PNG) — Visually impaired reader at mechanical Perkins Brailler with Samin Yeasar observing
  - `du-photo-3-testing.jpg` (`1024×617` RGB JPEG) — Side-by-side Perkins Brailler & BrailleBridge testing
  - `du-photo-4-guided.jpg` (`1024×605` RGB JPEG) — Guided six-dot chording trial at DU Resource Centre computer lab

### 1.6 Verified Website Claims, Stats & Discrepancies
- **Cost (`index.html:1859-1878`, `llms.txt:14`)**: `~$11.70 USD` parts BOM (ESP32 `$5.00`, Outemu Red ×8 `$3.00`, 3D-printed keycaps ×8 `$1.00`, Perfboard `$0.80`, PLA 30 g `$1.20`, M3 screws/wire/solder `$0.70`), `<$15 USD` complete device; compared against Perkins Brailler `$600–$1,000+` (`index.html:1874`) and commercial digital `$1,000–$5,000+` (`index.html:1875`). (Note: `README.md:94,285-292` breaks down PCB v4 BOM at `$11.70` standard build using `$4.50` ESP32, `$1.60` switches, `$0.80` keycaps, `$1.10` PCB v4, `$2.20` 110 g PLA, `$1.50` power/fasteners, and compares Perkins at `$750–$950` and refreshable displays at `$1,500–$3,500+`).
- **External Citations Check**: `website/` contains **zero** external epidemiological stats (no WHO, IAPB, UNESCO, or BMJ Open numbers in `website/index.html` or `llms.txt`). External global/regional blindness stats must come from verified WHO/IAPB/UNESCO sources (handled in Survey Explorer 2 / Expansion Sheet).
- **Important Timing Discrepancy on Website**: `website/index.html:342,526,562,1792` still contain legacy references to a `180 ms` chord detection window, whereas `website/index.html:1037,1307-1308,1340,1817` and `website/llms.txt:27` and `braile/braile.ino:164-165,250-251` confirm the current firmware uses **decode-on-release** (`DEFAULT_WINDOW_MS = 0`, `15 ms` debounce, `100+ WPM` peak / `40–70 WPM` sustained) and explicitly state it replaced the legacy `180 ms` timer.

---

## 2. Desktop Suite Light-Mode Screenshots (`light_*.png`)

Location: `C:\Users\Samin Yeasar\.gemini\antigravity\brain\892defb0-e231-43c2-8bb9-8fd64cc35d5d\` (duplicated in `scratch\`). All 4 are crisp `1600×1000` RGB PNGs matching `braille-desktop/main.py` (`ThemePalette.LIGHT`: `#FAF6F0` window, `#EDF1FA` desk, `#FFFDF9` paper, `#001242` navy, `#FF7315` orange).

| Filename | Dimensions | Active Mode & Depicted UI Features |
|---|---|---|
| `light_student.png` | `1600×1000` PNG | **Student Mode**: Global top bar (`b°` icon + `BrailleBridge`, segmented tabs `Student \| Teacher \| Exports \| Learn`, `T Teacher`, `Timing`, `Disconnected`). 2-row Word-style ribbon: Row 1 has device selector (`Bluetooth HID Keyboard (Direct Input)`), `Scan BLE`, `115200 baud`, orange `Connect`, `Mirror to Teacher`, `Ready`; Row 2 has `Sound OFF`, `Boost 200%`, `English`, `Caps OFF`, `Shift`, `Braille Pad`, navy `Save to Exports`, `Clear`. Centered white Word paper sheet (`STUDENT DOCUMENT`, `EN`, `Lowercase`, `0 words · 0 chars`, `"Type on BrailleBridge..."`, bottom `Translate document:` + `English` dropdown + `Translate` button). |
| `light_teacher.png` | `1600×1000` PNG | **Teacher Mode**: Top ribbon with `New Student Name (e.g. Sarah Ahmed)`, connection type (`Bluetooth LE`), device dropdown, baud (`115200`), `+ Add Student`, `Scan BLE`, `5 students · 0 total characters`, `Export All`, `Clear All`. Horizontal **Student Document Tab Bar** showing 5 student tabs (`○ Student View (Mirror) (0)` active with navy fill + orange bottom border, plus 4 more tabs). Centered Word paper sheet with `SV` avatar badge, `Student View (Mirror)`, `BLUETOOTH · MIRROR · Offline · 0 chars`, `MiniBrailleCell` 6-dot indicator, `Test`, `Export`, `Clear`, `Remove`, and `"Live student document..."` canvas. |
| `light_exports.png` | `1600×1000` PNG | **Exports Mode**: Top ribbon (`All Writing (0 sessions)`, `English`, `Translate`, `Plain Text`, `Export All`, `Save .txt`). Left `STUDENTS` sidebar card (`SV Student View (Mirror)`, `Clear Saved Logs` button). Centered Word paper sheet displaying selected student's formatted session reader (`Student View (Mirror)`, `0 Session(s) · 0 Words · 0 Chars`, `"No writing saved yet."`). |
| `light_learn.png` | `1600×1000` PNG | **Learn Mode**: Two stacked cards: (1) **Freeplay** (`"Type on BrailleBridge or keyboard to hear each character and word."`, `English` / `বাংলা` toggle, text input, `"Spoken words appear here"` box, `Repeat Last Word`, `Export Progress`, `Clear`); (2) **Chord Lookup** (`"Enter text to view the 6-dot Braille chord sequence."`, `English` / `বাংলা` toggle, input `"e.g. Hello World or বাংলা"`, navy `Show Codes` button). |

---

## 3. Root Codebase, Firmware, Desktop Suite & PCB v4 (`c:\Projects\braile_bridge\`)

### 3.1 Package Directory Check
- `c:\Projects\braile_bridge\APICTA_Championship_Package\` **exists as an empty directory** (0 files/subdirectories).

### 3.2 ESP32 Firmware (`braile\braile.ino`, `BBKeyboard.h`, `BBKeyboard.cpp`) & Multi-ESP32 Demo Sketches
- **Main Firmware (`braile\braile.ino`, v2.1 2026-11-20)**:
  - **GPIO Mapping (`braile.ino:8-15`)**: `DOT_1 = 14`, `DOT_2 = 12` (boot-strapping pin, kept free of external pull-up), `DOT_3 = 13`, `DOT_4 = 27`, `DOT_5 = 26`, `DOT_6 = 25`, `SPACE = 33`, `SHIFT = 32` — all `INPUT_PULLUP` active-LOW (`braile.ino:232,285-292`).
  - **`BrailleEntry` Dictionary (`braile.ino:22-92`)**: Exactly **54 entries** covering 26 Grade-1 English letters (`a–z`, with `i=0b001010`, `s=0b001110`, `t=0b011110`, `w=0b111010`), Bharati Bangla vowels (`অ আ ই ঈ উ ঊ এ ঐ ও ঔ`), consonants (`ক–হ`, `ক্ষ`, `ৱ`, `ড়`), halant (`্`), anusvara (`ং`), candrabindu (`ঁ`), and convenience chords (`ি`, `ূ`, `স`).
  - **Modifier Layers (`braile.ino:95-145,484-531`)**:
    - `Shift + a–j` (`numberChords[10]`) → digits `1–0`.
    - `Shift + chord` (`shiftSymbols[9]`) → `+ - × = ÷ , ; : .`.
    - `Shift + Bangla vowel` (`banglaShiftMap[10]`) → 9 Bangla dependent vowel signs (`া ি ী ু ূ ে ৈ ো ৌ`).
    - `Dot 6` alone (`0b100000`) → Braille Capital Sign (`CAPS_ONCE` → `CAPS_LOCK` → `CAPS_OFF`, `braile.ino:470-482`).
    - `Shift` tap (`25–1500 ms`, `100 ms` cooldown, no dots pressed) → Backspace (`KEY_BACKSPACE` + `SYSTEM:BKSP`, `braile.ino:265-267,346-349,442-449`).
    - `Dots 4+5+6` (`0b111000`) held `500 ms` → toggle `LANG:en` ↔ `LANG:bn` (`braile.ino:396-412`).
  - **Decode-on-Release Timing (`braile.ino:164-194,252-257,414-438`)**: `DEFAULT_DEBOUNCE_MS = 15` (tunable `5–50 ms` via `DEBOUNCE:<ms>`), `DEFAULT_WINDOW_MS = 0` (`0` = decode immediately on full release for `100+ WPM`; tunable `50–300 ms` via `WINDOW:<ms>`), `CHORD_HOLD_MAX_MS = 5000` stuck-key safety.
  - **Dual Transport & UTF-8 Guard (`BBKeyboard.h:23-25`, `BBKeyboard.cpp:106-158,582-609`, `braile.ino:451-463`)**: Advertises BLE HID Keyboard (`0x1812`) + BLE Nordic UART Service (`6E400001-B5A3-F393-E0A9-E50E24DCCA9E`, TX `...0002`, RX `...0003`, MTU `247`) + USB Serial (`115200` baud). ASCII (`< 0x80`) goes to both BLE HID and stream; multi-byte UTF-8 Bangla goes only to BLE NUS + USB Serial so the BLE HID stack never deadlocks.
  - **Hamming Distance Note**: No `hamming` code or calculation exists in the root repository (`braile/`, `braille-desktop/`, `website/`). Any Hamming-distance analysis for the Q&A appendix must be mathematically computed from the 6-bit `brailleDict` masks (or sourced from `Indonesia Version Docs` if present there).
- **Multi-ESP32 Classroom Demo Firmwares (`braile_bridge_2\braile_bridge_2.ino`, `braile_bridge_3\braile_bridge_3.ino`)**:
  - `BrailleBridge 2` (`213 lines`) and `BrailleBridge 3` (`213 lines`) advertise over BLE NUS (`6E400001-...`), wait for connection or `SYSTEM:START`/`RESET` (over BLE NUS RX or USB Serial), then type realistic beginner Perkins Brailler student paragraphs character-by-character with finger-placement delays, Dot-6 capitalization pauses, and 4% simulated beginner typos + `SYSTEM:BKSP` self-corrections.

### 3.3 Desktop Suite (`braille-desktop/`) & `BrailleBridge_v12.exe`
- **Executable**: `c:\Projects\braile_bridge\braille-desktop\dist\BrailleBridge_v12.exe` (`37,974,510 bytes`), built from `BrailleBridge_v12.spec` (`main.py` with hiddenimports `bleak`, `winrt.windows.devices.radios`, `serial`, `serial.tools.list_ports`).
- **Dependencies (`requirements.txt`)**: `PyQt6>=6.6.0`, `bleak>=0.22.0`, `pyserial>=3.5`, `pyttsx3>=2.90` (plus Windows `winrt` & PowerShell SAPI5 PCM software booster `100%–300%` in `protocol.py:331-463`).
- **Hybrid BLE + USB Failover & Multi-ESP32 Relay (`relay.py:309-823`)**:
  - `BleManager.scan_devices()` auto-enables Windows Bluetooth radio via WinRT (`Radio.set_state_async(RadioState.ON)`), scans via `BleakScanner`, and also enumerates USB-powered ESP32 UART bridges (`CP210x` → `BrailleBridge 2` `70:4B:CA:04:33:C2`, `CH9102`/`CH340` → `BrailleBridge 3` `E8:6B:EA:4C:71:03`) attaching `'usb_fallback': p.device` (`relay.py:464-497`).
  - `RelayManager.open_port()` attempts genuine wireless BLE GATT connection first (`relay.py:722-737`); if BLE fails while plugged in over USB, it seamlessly falls back to opening `usb_fallback` serial at `115200` baud with `dtr=False, rts=False` (preventing ESP32 reset) and sends `\nSYSTEM:START\n` (`relay.py:739-778`).
  - `_monitor_loop()` polls every `3.0 s` (`SCAN_INTERVAL`) to hot-plug discover and auto-reconnect dropped BLE/Serial connections (`relay.py:1084-1123`).
- **Student Document Tabs & Classroom Privacy (`main.py:970-1161, 2390-2465`, `website\index.html:382-432,641`)**:
  - Teacher Mode provides a horizontal Student Document Tab Bar (`teacher_tabs_bar`) switching between each student's Microsoft Word–style live paper sheet, with `SmartFormatter` (`relay.py:88-306`) structuring prose, headings, questions, answers, math, and lists, plus `Export All` / `Save .txt` logs.
  - Exam privacy: blind students type silently on 8 linear switches without speaking answers aloud to a human scribe; outputs stream digitally to their screen reader (BLE HID) and teacher console (BLE NUS / USB Serial).

### 3.4 Commercial Carrier PCB — `BB1 Wiring Board v4` (`hardware\bb1_wiring_board_v4\`)
Source: `hardware\bb1_wiring_board_v4\FINAL_REPORT_v4.md` & `exports\bb1_wiring_board_v4_pins.csv` & `gerbers\`.
- **Dimensions & Stackup**: `66.0 × 52.0 × 1.2 mm` (`1.5 mm` corner radius), 2-layer FR-4, 1 oz copper, Lead-Free HASL, JLCPCB Gerber package (`bb1_wiring_board_v4_jlcpcb.zip`).
- **Traces, Pours & Vias**: `1.00 mm` power traces (`BAT_POS`, `SW_BACK`, `MOD_IN`, `V5_MOD`, `DIODE_IN`, `VIN`), `0.30 mm` switch signal traces (`D1–D6`, `SPACE`, `SHIFT`), dual `F.Cu`/`B.Cu` GND pours, `31` vias (`27` GND stitching + `4` signal), `15` active copper nets, `12` GND pins.
- **Verification**: `0` ERC errors/warnings, `0` DRC violations, `71` pins checked (`41` connected, `30` NC), `0` netlist-to-PCB mismatches.
- **Exact `J5` & `JP1` Pinout (`bb1_wiring_board_v4_pins.csv:66-72`, `FINAL_REPORT_v4.md:26-41`)**:
  - `J5` (`1×04` socket, Pololu S9V11F5 5V buck-boost): Pin 1 = `VIN` (`MOD_IN`), Pin 2 = `GND` (`GND`), Pin 3 = `VOUT` (`V5_MOD`), Pin 4 = `EN` (`NC`).
  - `JP1` (`1×03` mode selector): Pin 1 = `SW_BACK`, Pin 2 = `DIODE_IN` (common to `D1` Anode → `VIN` at `J2.19`), Pin 3 = `V5_MOD`.
    - Jumper `1-2`: Direct `4×AA` alkaline bypass (max `6.5 V`, `J5` optional/unpopulated).
    - Jumper `2-3`: Regulated `5 V` buck-boost via `D2` (`1N5819` reverse-battery guard) + `J5` (`3–16 V` max input; supports NiMH, 2–3×AA, Li-ion, 9V, or 3–16V DC wall adapter).
    - `D1` (`1N5819`): USB back-feed isolation into `J2.19` (`V5/VIN`).
- **Discrepancy Warning in Root `README.md`**: `README.md` lines `195-200`, `270-279`, and `396-400` contain a stale pinout (`D1=12, D2=14, D3=27, D4=26, D5=25, D6=33, SPACE=32, SHIFT=23`, `J5` with `EN` on pin 2, `J4.19` VIN). **Authoritative truth** across `braile/braile.ino`, `bb1_wiring_board_v4_pins.csv`, `FINAL_REPORT_v4.md`, and `website/index.html` is: `D1=14, D2=12, D3=13, D4=27, D5=26, D6=25, SPACE=33, SHIFT=32`, `J2.19 = VIN`, and `J5 = [1:VIN, 2:GND, 3:VOUT, 4:EN(NC)]`.
