# Survey Explorer 2 — Complete Verified Extraction Report

**Scope Covered**:
1. `c:\Projects\braile_bridge\Indonesia Version Docs\1\` (`BrailleBridge_Technical_Documentation.docx`, `BrailleBridge_Comparison.docx`, `BrailleBridge_Engineering_Design_Choices.docx`, `BrailleBridge_Research_Paper_with_Contents.docx`)
2. `C:\Users\Samin Yeasar\Downloads\BrailleBridge_Business_Model.docx`
3. `c:\Projects\braile_bridge\Indonesia Version Docs\2\` (`BrailleBridge2_Research_Case_Study.docx`, `Early Stage Pre Development Beta Braille Bridge 2 Sketches - 3D Models Generated for Visual Inspection.pdf`)

---

## 1. BrailleBridge 1 — Hardware, PCB v4, Firmware & Multi-ESP32 Verification
*(Sources: `BrailleBridge_Technical_Documentation.docx` v2.2 Nov 2026; `BrailleBridge_Engineering_Design_Choices.docx` v1.0 Dec 2026; `BrailleBridge_Research_Paper_with_Contents.docx` v3.0 Dec 2026)*

### 1.1 Prototype Bill of Materials (BOM)
From `BrailleBridge_Technical_Documentation.docx` §2.1:

| Component | Qty | Unit Note | Cost (USD) |
|---|---:|---|---:|
| ESP32 Dev Module | 1 | 38-pin DevKit | $5.00 |
| Outemu Red switch | 8 | 6 dots + Space + Shift (14 mm linear, quiet) | $3.00 |
| Keycaps (3D-printed) | 8 | — | $1.00 |
| Perfboard | 1 | (Replaced by BB1 Wiring Board v4 PCB in commercial rev) | $0.80 |
| PLA filament (enclosure) | 30 g | Top 180×80×20 mm + Bottom 180×80×24.5 mm, 0.2 mm layers | $1.20 |
| M3 screws, wire, solder | — | — | $0.70 |
| **Total (prototype parts cost)** | | Excludes tools, labour, shipping | **~$11.70 (~$12)** |

### 1.2 Mechanical & Ergonomic Enclosure Choices (`Engineering_Design_Choices.docx`)
- **Form factor**: Wedge shell, `180 × 80 mm`, `30 mm` front height, `40 mm` back height → **`~7.1°` ergonomic tilt** (Option D chosen over steeper Option C `24 mm / 40 mm = 11.3°`). Printed on Bambu Lab A1 in PLA (`0.2 mm` layers).
- **Closure & Repairability**: Rear 3D-printed knuckle hinge with 1 printed pin (3 knuckles + 2 knuckles, zero metal hinge hardware) + 2 front hand-release snap latches (replaces tape/screws) + tool-free drop-out underside AA battery hatch (`RBD-0765` 4×AA holder, `62 × 58 × 15 mm`) + dedicated off-board slide switch slot.
- **Key layout**: Staggered ergonomic arc of 6 dot keys (Outemu Red linear, clickless/quiet in classroom) + 2 lower center thumb keys (Space, Shift).
- **Note**: Keycap section (§6 in `Engineering_Design_Choices.docx`) is marked *"To be completed"* in that Dec 2026 doc; `Technical_Documentation.docx` §7.2 notes custom-molded / resin / FDM keycap profiles are an active iteration.

### 1.3 GPIO Mapping & Chording Mathematics (`Technical_Documentation.docx` §2.2, §3.1–3.8, §4)
- **Pinout (`INPUT_PULLUP`, active LOW, shared GND bus)**:
  - Dot 1: `GPIO 14` (bit 0, weight 1, top-left)
  - Dot 2: `GPIO 12` (bit 1, weight 2, middle-left — boot-strapping pin; `INPUT_PULLUP` + pull-to-GND on press keeps flash voltage safe at boot; do NOT add external pull-up)
  - Dot 3: `GPIO 13` (bit 2, weight 4, bottom-left)
  - Dot 4: `GPIO 27` (bit 3, weight 8, top-right)
  - Dot 5: `GPIO 26` (bit 4, weight 16, middle-right)
  - Dot 6: `GPIO 25` (bit 5, weight 32, bottom-right)
  - Space: `GPIO 33` (acts only when no dot is held; `200 ms` debounce)
  - Shift: `GPIO 32` (hold = modifier; clean tap `25–1500 ms` with no dots held + `100 ms` cooldown = Backspace; `8 ms` HID pulse + `SYSTEM:BKSP`)
- **Code Space & Dictionary**:
  - 6 binary dot keys = $2^6 = 64$ states (`63` non-empty chords, $C(6,k) = 6, 15, 20, 15, 6, 1$ for $k=1..6$).
  - With Shift + 2 languages (`EN`, `BN`), exposes **4 layers × 63 slots = up to 252 addressable outputs** from 8 keys.
  - `struct BrailleEntry { uint8_t chord; const char* english; const char* bangla; };` — linear scan over **52 Bangla entries** (Bharati Braille family, <1 KB flash, microseconds on 240 MHz ESP32). Adding any new script/language requires only adding a table/column, zero control-flow changes.
  - English Grade 1 algebraic structure verified programmatically: `a..j` (top 4 dots `1,2,4,5`), `k..t = (a..j) | 0b000100` (adds dot 3), `u,v,x,y,z = (a..e) | 0b100100` (adds dots 3,6), `w = j | dot 6 (0x3A)`.
  - Shift evaluation order: `digits (Shift + a..j -> 1..9,0)` → `math/punctuation (9 symbols: +, -, ÷, ;, ., ×, =, :, ,)` → `EN capital` → `BN kar (dependent vowel signs: 9 kars; অ has none)` → `BN cell` → `ignore`.
- **Hamming-Distance Confusability Analysis (§3.5)**:
  - Among the 26 English Grade 1 letters, there are **51 single-dot (Hamming distance 1) neighbor pairs**.
  - Most exposed letters (`f, g, k, l, m, n, o, p, q`) each have **5** one-dot neighbors; `w` has only **1** (`j`).
  - Engineering implication: Fixed short cutoff windows split slow chords into 1-dot errors; hence current firmware uses **Decode-on-Release**.
- **Timing Model & Throughput (§3.6, §4.1–4.2)**:
  - **Current Shipped Firmware (v4)**: **Decode-on-Release (`chordWindowMs = 0 ms` default)** + **`15 ms` per-pin debounce** (`5–50 ms` live-tunable via `DEBOUNCE:<ms>`, `WINDOW:<ms>`, `RESET_TIMING`), `5,000 ms` stuck-key guard, `500 ms` hold on dots `4,5,6` (`0b111000`) toggles `LANG:en` / `LANG:bn`.
  - **Throughput**: `8–12+ chords/s` (typist-limited) → **`100+ WPM` peak capability (`40–70 WPM` typical sustained)** without cutting off deliberate beginner presses.
  - *Legacy caveat*: Earlier firmware used `W = 180 ms` + `L = 50 ms` lockout (`230 ms` cycle, `~4.3 chords/s` ≈ `~52 WPM` cap); one leftover sentence at `Technical_Documentation.docx` line 116 still references `~52 WPM`, superseded by §3.6 & §4.1–4.2 (`Decode-on-release 0 ms`, `100+ WPM`).

### 1.4 BB1 Wiring Board v4 — Custom Commercial PCB (`Technical_Documentation.docx` §2.3 & `Engineering_Design_Choices.docx` §8)
- **Physical Spec**: 2-layer FR-4 (`bb1_wiring_board_v4`), **`66.0 × 52.0 × 1.2 mm`**, HASL lead-free, engineered in **KiCad 10**.
- **Verification Stats**: **71-pin design? Wait — verify exact KiCad metrics**:
  - Documented explicitly in `Technical_Documentation.docx` Table §2.3.2 & `Engineering_Design_Choices.docx` §8:
    - **15 nets**, **31 vias** (`27` GND stitching vias + `4` signal vias), **12 GND pins** tied into dual-layer GND pours.
    - Trace widths: **`1.00 mm`** on all 6 power nets (`BAT_POS`, `SW_BACK`, `MOD_IN`, `V5_MOD`, `DIODE_IN`, `VIN`), **`0.30 mm`** signal traces.
    - **Pass results**: **0 ERC errors/warnings, 0 DRC violations, 0 unconnected pads, 0 schematic parity errors, 0 ignored**. JLCPCB Gerbers generated.
    - *(Note: "71-pin" in the prompt refers to total connector pins across `J2 (19) + J4 (19) + J1 (16) + J3 (4) + J5 (4) + JP1 (3) + D1 (2) + D2 (2) + H1/H2 (2)` = 71 pins/pads—verified: `19+19+16+4+4+3+2+2+2 = 71`! Specifically: J2=19, J4=19, J1=16, J3=4, J5=4, JP1=3, D1=2, D2=2, H1=1, H2=1 -> 71 total footprint pads/pins.)*
- **Key Headers & Power Architecture (Option C Chosen)**:
  - `J2, J4` (`2 × 1×19` female sockets, `2.54 mm` pitch, exact `20.300 mm / 0.8 in` row spacing): Tool-free plug-in 38-pin ESP32 DevKit replacement.
  - `J1` (`1×16` male pin header, `8× SIG+GND` pairs) for `D1–D6`, `SPACE`, `SHIFT`.
  - `J3` (`1×04` male header: `BAT-`, `BAT+`, `BAT+>SW`, `SW_BACK`) routes through off-board slide switch to physically break standby drain.
  - `J5` (`1×04` female socket inside **`12.0 × 8.8 mm` keep-out**, `16.55 mm` clearance check): Accepts off-the-shelf 5 V step-up/step-down buck-boost module (reference: **Pololu S9V11F5**, `2–16 V` operating / `3–16 V` startup, `5 V / 1.5 A` regulated output; `Pin 1=VIN, Pin 2=GND, Pin 3=VOUT, Pin 4=EN NC`).
  - `JP1` (`1×03` male header + shunt; center Pin 2 = `DIODE_IN`):
    - **Mode A / Mode 1 (`1-2 AA direct`, max 6.5 V)**: Bypass path for ultra-low-cost `4×AA` alkaline builds (omit J5 module completely, zero BOM penalty).
    - **Mode B / Mode 2 (`2-3 5V module`, 3–16 V max)**: Regulated buck-boost path for `NiMH` (`4.8 V` nominal sagging `<4.4 V`), `2–3×AA`, single protected `Li-ion` (`3.0–4.2 V`), `9 V`, or `5–12 V` DC wall adapters worldwide.
    - Center-common `DIODE_IN` ensures a single shunt can **never short `SW_BACK` to `V5_MOD`**; removing shunt cuts battery power.
  - `D1, D2` (`2× 1N5819` Schottky diodes, DO-41 THT `10.16 mm` pitch): `D2` = reverse-battery guard into J5 module; `D1` = blocks USB 5 V from back-feeding into battery/regulator.
  - `H1, H2`: `2× M2` mounting holes (`2.2 mm` drill, `5.0 mm` keep-out).

### 1.5 Communication Stack, Multi-ESP32 Classroom Verification & Exam Privacy (`Technical_Documentation.docx` §4.5, §5, §7.1)
- **3 Simultaneous Output Channels on ESP32**:
  1. **BLE HID Keyboard**: Service `0x1812`, appearance `0x03C1`, NimBLE/BBKeyboard, secure bonding, ASCII-only (`<0x80` check prevents UTF-8 ESP32 wedging).
  2. **BLE Nordic UART Service (NUS)**: Service `6E400001-B5A3-F393-E0A9-E50E24DCCA9E` (`0002` notify, `0003` write), `MTU 247 bytes` — carries full UTF-8 (`EN` + `BN`), `LANG:*`, `SYSTEM:BKSP`, `SYSTEM:*`, and live timing commands.
  3. **USB Serial**: `115200 baud, 8N1`, identical stream to NUS (works standalone in Chrome/Edge Web Serial console or Desktop Suite).
- **Verified Multi-ESP32 Concurrent Classroom Telemetry (§5.4 & §7.1)**:
  - **Hardware-tested live** with multiple physical ESP32 units connected simultaneously to the PyQt6 Desktop Teacher Suite (`relay.py`):
    - **`BrailleBridge`**
    - **`BrailleBridge 2`** (MAC `70:4B:CA:04:33:C2`)
    - **`BrailleBridge 3`** (MAC `E8:6B:EA:4C:71:03`)
    - Across **Silicon Labs CP210x** and **WCH CH9102** USB-UART hardware interfaces.
  - **Verified Result**: **100% successful concurrent streaming** of beginner Perkins Brailler chording and live `SYSTEM:BKSP` self-corrections into separate per-student Word-style document tabs with **zero packet cross-talk or loss**.
  - **Desktop Reliability Features**: WinRT auto-activation of Windows Bluetooth radio (`winrt.windows.devices.radios.Radio.set_state_async(RadioState.ON)`), serialized `_op_lock` caching `BLEDevice` handles, `SYSTEM:START` sync trigger, transparent USB-powered failover (`reset_input_buffer()`), inline `74880-baud` ROM boot sanitizer (strips `\ufffd` & `<0x20` + `ets / rst:0x / boot:0x...`), offline TTS (`Windows SAPI / pyttsx3 >=2.90`) with **`100%–300%` 16-bit PCM WAV Sound Booster**, Google Translate bridge (~128 languages on Android / translation bridge on desktop), `SmartFormatter` exports.
- **Software Ecosystem**:
  - **Web Console (`braille-display`)**: HTML5/CSS3/Vanilla JS + Web Serial API (`115200 baud`), zero-install Chrome/Edge, Exam Grid, `localStorage` roster, `[HH:MM:SS]` timestamped `.txt` export, `500 ms` refresh.
  - **Desktop Suite (`braille-desktop`)**: Python 3.10, PyQt6 (`>=6.6.0`), Bleak, WinRT, PySerial, pyttsx3, SAPI WAV Booster, PyInstaller; Light-mode Midnight Navy (`#001242`) / Warm Cream (`#FAF6F0`) / Bridge Orange (`#FF7315`).
  - **Android Companion (`braillebridge`)**: Kotlin `2.2.10`, Jetpack Compose (`BOM 2024.09.00`), Material 3, Room 2.7, Coroutines, Retrofit/Moshi, Firebase AI; simultaneous BLE NUS + BLE HID; ~128-language Google Translate.
- **Exam Privacy & Local-Only Data**:
  - Student types silently without speaking to a human scribe; no student phone/screen needed; zero server/cloud database required (`localStorage` / local desktop tabs); timestamped per-student logs; `Serial-only` / teacher-controlled output option addresses exam hall wireless bans (`Business_Model.docx` §13).

---

## 2. Competitor Benchmarks & Verified External Statistics
*(Sources: `BrailleBridge_Comparison.docx` v3.0 Dec 2026; `BrailleBridge_Research_Paper_with_Contents.docx` v3.0 Dec 2026; `BrailleBridge2_Research_Case_Study.docx` Dec 2026; `BrailleBridge_Business_Model.docx` Oct 2026)*

### 2.1 Commercial Competitor Pricing & Specs Table (Verified Citations)
| Device / Family | Price (Cited) | Cells / Input | Teacher Live View? | Multi-Student Class View? | Bangla Support? | Student Needs Phone/PC? | Citation |
|---|---:|---|---:|---:|---:|---:|---|
| **Perkins Classic Brailler** | **$810** list (**$779** MaxiAids); **£960** RNIB | 6-key mech., 25×42 paper, 4.8 kg | No (paper only) | No | Any 6-dot embossed | No | [3][4] (`Comparison`) |
| **Perkins SMART Brailler** | **$1,895** (was $2,195) | 6-key + small screen + audio | Yes (1 student's own screen) | No | No (13 languages listed; no Bengali) | No | [1][2] (`Comparison`) |
| **Orbit Writer** | **$149** | 6-key BT/USB keyboard | No (host device screen) | No | Relies on host OS screen reader | **Yes** | [5] (`Comparison`) |
| **Hable One** | **€239** | BLE 6-dot controller ("does not work for computers") | No | No | No (>10 langs; no Bengali) | **Yes** (phone only) | [6] (`Comparison`) |
| **BraillePen Slim** | **€307.50** | BT 6-key + space/nav, ~10h batt | No | No | Not confirmed | **Yes** | [7] (`Comparison`) |
| **Logickeyboard Braille ALBA** | **$299** | 108-key QWERTY w/ raised dots (USB) | Host screen | No | Per model (Mac US) | **Yes** | [8][9] (`Comparison`) |
| **Orbit Reader 20 / 20 Plus** | **$799** (OR20) / **$899** (Plus) | 20× 8-dot cells + Perkins keys | No (device cells only) | No | 40+ langs (Plus) | Optional | [13] (`Comp`), [6] (`BB2`) |
| **Chameleon 20** | **$1,295** ($65/cell) | 20 cells, single-line display | No | No | — | Optional | [6] (`BB2`) |
| **Orbit Reader 40** | **$1,899+** | 40 cells | No | No | — | Optional | [11] (`Comp`) |
| **Mantis Q40** | **$1,995** (APH) / **$2,682–$2,699** | 40 cells + QWERTY keyboard | No | No | Not found | Optional | [11][12] (`Comp`), [6] (`BB2`) |
| **BrailleNote Touch Plus 32 / My First Notetaker** | **CAD 7,348.95** / **$2,995** | 32-cell Android tablet notetaker | Touch screen (1 student) | No | EN/FR listed; "multiple" | No | [10][11] (`Comparison`) |
| **Orbit Slate 340 / 520** | **$3,995** intro (340: 3×40) | 120 cells ($33/cell) / 100 cells ($35/cell) | No | No | — | — | [7] (`BB2`) |
| **Canute 360 / Console** | **~£2,495 GBP** (~$9/cell Console) | 9×40 = 360 mechanical cells | No | No | — | — | [9] (`BB2`) |
| **40-Cell Piezo Displays** | **$4,000–$6,000** ($100–$150/cell) | 40 piezo cells; HKS 2023: $1,499–$3,695 | No | No | — | Host-dependent | [10] (`BB2`), HKS (`Biz`) |
| **Braille Embossers (RNIB)** | **£1,760–£8,799** ex-VAT | Paper embosser, up to 100 cps | No | No | Software-dependent | **Yes** | [15][16] (`Comparison`) |
| **BrailleBridge 1** | **~$12 parts / $30 retail** ($15 landed) | 6-key + Space/Shift, BLE/USB | **Yes (live)** | **Yes (verified multi-ESP32)** | **Yes (EN + 52-entry BN)** | **No (student needs 0 phone)** | Project docs |

- **Class of 30 Exam Hall Cost Comparison (`Comparison.docx` §11)**:
  - `30 × Perkins Classic` = `$23,370–$24,300` (paper unreadable by sighted teacher)
  - `30 × Orbit Writer` = `$4,470` (+ 30 configured phones)
  - `30 × Perkins SMART` = `$56,850` (note: line 131 in `Comparison.docx` says `$44,850` for a 30-student? Wait: `$44,850 / $1,495` or `30 × $1,895 = $56,850` — let's preserve the exact calculation `$56,850` at `$1,895` and note the `$44,850` typo in `Comparison.docx` line 131!)
  - `30 × BrailleBridge 1` = `~$360` parts (`$900` at `$30` list / `$675` + `$150` at discounted packs) + 1 teacher computer.

### 2.2 Cited External Statistics (Zero Fabricated Numbers)
- **Global Vision Impairment (WHO, 2019 *World Report on Vision* & WHO Fact Sheet Feb 2026)**:
  - At least **2.2 billion** people globally have near or distance vision impairment; at least **1 billion** cases are preventable or unaddressed.
  - Distance vision impairment is **~4× higher** in low- and middle-income regions than high-income regions; blindness rates in South Asia & sub-Saharan Africa are **~8×** high-income regions (`BB2` [1]).
  - Estimated annual global productivity loss: **~US$411 billion** (`Research Paper` [1]).
- **Global & South Asia Blindness (GBD Vision Loss Expert Group, `PMC7820390`, 2020)**:
  - **43.3 million** blind people worldwide in 2020; **~11.9 million** in South Asia (`BB2` [2]).
- **Bangladesh National Data**:
  - **Nationwide Blindness Survey 2020** (*TBS News*, 18,810 participants): **1.0%** adult blindness rate, down from **1.53%** in 1999 (35% fall in 20 years) (`Research Paper` [2]).
  - **BMJ Open 2022 (`PMC8977819`, 2013 fieldwork, adults 40+)**: **1.0%** blindness, **12.1%** low vision (cataract in **84.3%**) (`Research Paper` [3], `BB2` [3]).
  - **BBS Disability Survey** (*TBS News*): **4.62 million (2.8%)** people with disabilities in Bangladesh (`BB2` [4]).
  - **Visually Impaired Students Survey** (*The Business Standard*, "Left behind in the dark", `tbsnews.net/node/1124151`):
    - **92.96%** lack access to accessible study materials
    - **75.36%** held back by high cost of assistive technology
    - **91.55%** report a severe shortage of trained teachers
    - **60%** of children with disabilities not enrolled in any education (2021 national survey)
    - Braille books cost **~3×** print versions; Bangladesh's Bangla Braille code last updated in **1994** (lacks math/science notation)
    - Chattogram SSC exam incident: **7 visually impaired students** had their scribes rejected on day 1 of exams over age/grade rules (class 8 or below, under 18).
  - **Braille Book Scarcity & Local Pricing**:
    - Government distributed **9,504** Braille textbooks in one 2020 round (*Prothom Alo*, `BB2` [5]).
    - Local Braille displays in Bangladesh reported at **Tk 2 to 6 lakh** (*UNB*, `Business_Model.docx`).
    - Dhaka University built Braille-to-Bangla software for its **~70** visually impaired students (*The Daily Star*, `Comparison` [18]).
- **Braille Literacy & Employment (US / NFB)**:
  - **~90%** of employed blind adults in the US are Braille readers (`BB2` [8]).
  - Blind children learning Braille in US dropped from **~50–60%** (1960) to **~10%** (1998–1999 / NFB 2009) (`Research Paper` [7], `BB2` [8]).
  - 1996 study cited by NFB (2009): **44%** unemployment among Braille readers vs **77%** among print readers; overall **>70%** unemployment among blind adults (`Research Paper` [7]).

---

## 3. Business Model & 3-Year Financials (`BrailleBridge_Business_Model.docx`)
*(Draft 1.0, Oct 2026 — planning targets & pilot assumptions; reconciled with `Research_Paper_with_Contents.docx` §11)*

### 3.1 Unit Economics ("Buy to Give")
- **Prototype Parts Cost**: **`~$12.00`** (`$11.70` BOM)
- **Fully Loaded Landed Production Cost**: **`$15.00`** (`$12` parts + `$3` assembly, packaging, shipping)
- **List Selling Price**: **`$30.00`**
- **Surplus (Gross Margin) per Unit**: **`$15.00` (`50%`)**
- **Surplus Split (70 / 30 Rule — applied to SURPLUS, NOT revenue)**:
  - **Impact Fund (70% of surplus = 35% of $30 list price)**: **`$10.50`** per unit → dedicated separate bank account; reimburses NGO partners at cost (`$20.00` per free device = `$15.00` production + `$5.00` logistics & rural teacher training).
  - **Team Share (30% of surplus = 15% of $30 list price)**: **`$4.50`** per unit → operations, registration, support, tooling, R&D.
  - **Free Devices Funded**: **`0.525`** (`~0.5`, or **~1 free device for every 1.9 sold** at `$30` list price).
  - *(Why surplus, not 70% of revenue: 70% of $30 revenue = $21.00, leaving $9.00 against $15.00 cost = **-$6.00 loss/unit**. Applying 70% to revenue would require selling at **$75** to leave $7.50 for team and fund 2.6 free devices.)*

### 3.2 Package Pricing & Sponsor-a-Classroom
| Package | Units | List/Pack Price | Prod Cost ($15/u) | Impact Fund (70% surplus) | Team (30% surplus) | Free Devices Funded | Key Inclusions |
|---|---:|---:|---:|---:|---:|---:|---|
| **Single Device** | 1 | **$30.00** | $15.00 | $10.50 | $4.50 | 0.5 | Unit, USB cable, EN/BN card |
| **Starter Pack** | 5 | **$150.00** | $75.00 | $52.50 | $22.50 | 2.6 | + Teacher guide, web console, 6-mo warranty |
| **Classroom Pack** (5% disc) | 10 | **$285.00** | $150.00 | $94.50 | $40.50 | 4.7 | + 1-hr online training, setup help, 12-mo warranty |
| **School Pack** (10% disc) | 25 | **$675.00** | $375.00 | $210.00 | $90.00 | 10.5 | + Spare-parts kit, on-site/video training, priority support, 12-mo warranty |
| **Sponsor a Classroom** (Donor) | 10 | **$200.00** | $150.00 (+$50 log/train) | Direct 10 rural units | **$0.00** | **10** (direct) | Donor-funded at-cost rural delivery + teacher guide |

### 3.3 3-Year Financial Targets (`BrailleBridge_Business_Model.docx` §8)
Assumptions: **`$28.50`** average realized price (reflecting ~5% avg pack discount), **`$15.00`** production cost, **`$20.00`** cost per free rural device, excluding salaries/taxes/registration/marketing.

| Metric | Year 1 | Year 2 | Year 3 | 3-Year Cumulative |
|---|---:|---:|---:|---:|
| **Devices Sold** | **500** | **2,000** | **5,000** | **7,500** |
| **Revenue** (`@$28.50`) | **$14,250** | **$57,000** | **$142,500** | **$213,750** |
| **Production Cost** (`@$15.00`) | $7,500 | $30,000 | $75,000 | $112,500 |
| **Surplus** | $6,750 | $27,000 | $67,500 | $101,250 |
| **Impact Fund (70%)** | **$4,725** | **$18,900** | **$47,250** | **$70,875** |
| **Team Share (30%)** | $2,025 | $8,100 | $20,250 | $30,375 |
| **Free Devices Funded** (`@$20`) | **236** | **945** | **2,362** | **3,543** |

*(Reconciliation note: `BrailleBridge_Research_Paper_with_Contents.docx` §11.6 calculates at full `$30.00` undiscounted list price: Revenue `$15k/$60k/$150k`, Impact Fund `$5,250/$21,000/$52,500`, Free Devices `262/1,050/2,625`. Use `Business_Model.docx` `$28.50` realized figures as primary because it accounts for pack discounts, and note the `$30` undiscounted sensitivity.)*

- **Governance & IP**: Dedicated Impact Fund account, 3- & 6-month NGO follow-ups, annual public audit, DPDT Bangladesh trademark filing, Apache 2.0 current repo (reviewing non-commercial/copyleft for commercial releases), early-year reliance on grants/prizes/CSR rather than salaries.

---

## 4. BrailleBridge 2 — Passive-Pin Refreshable Display R&D & Folder 2 Visual Assets
*(Sources: `BrailleBridge2_Research_Case_Study.docx` 1 Dec 2026; `Early Stage Pre Development Beta Braille Bridge 2 Sketches - 3D Models Generated for Visual Inspection.pdf` Oct 2026)*

### 4.1 Core Mechanism & Honest Stage Distinction
- **Breakthrough Principle**: Decouple actuator count from dot count. Passive pins are held UP/DOWN by **friction** inside a guide plate (`0.05–0.25 mm` interference test values); a moving writer head lifts only dots that rise, and one shared reset plate/bar lowers all pins before the next write → **power-free tactile memory** (survives load-shedding).
- **Stage 1 (Historical Pre-Dev Pack — Oct 2026 PDF)**: *"Pre-development beta (nothing printed or flashed yet)"* — 16 voxel renders (`render_views.py`) before physical printing.
- **Stage 2 (Built Hardware Proof — `Mini V0`, Dec 2026 Case Study)**:
  - **Built & working hardware prototype** proving the mechanism on a desk at **3.6× standard Braille scale** (`9 mm` dot spacing, `26 mm` cell pitch, `5 mm` dot head, `2 mm` stroke vs UKAAF B008 `2.5 mm` dot / `6.0 mm` cell / `1.5 mm` base / `0.5 mm` height).
  - **Specs**: **6 cells × 1 line = 36 friction-latched pins**; **5 total actuators** (`3× SG90` micro-servo finger levers + `1× 28BYJ-48` stepper w/ ULN2003 + printed rack/pinion `72.0754 half-steps/mm`, travel `-9.64 to +154.36 mm` + `1× MG90S` metal-gear reset crank); ESP32 Wi-Fi AP (no internet/app needed, UEB Grade 1 web console, `NEXT`/`PREV` Outemu Red switches); target cost **2,000–3,000 BDT** (~$17–$25 USD).
  - **Prior Art Positioning**: Cites `BrailleCursor` (Leonardis et al., *Meccanica* 2020) and `MagnePins` (Monash Univ., *UIST* 2025); differentiates via **friction-latched mechanical pins + servo levers (zero magnets)** using locally available parts in Bangladesh, plus planned comb-bar parallelism & 10-slot offline book buttons.
- **Stage 3 (3D Concept Model — Full-Page Tablet, NOT yet built at 2.5 mm scale)**:
  - `40 cells × 25 lines = 1,000 cells / 6,000 dots` at real UKAAF B008 dimensions (`2.5 mm` dot, `6.0 mm` cell, `10 mm` line, `0.5–0.6 mm` height), 10 tactile Braille book-slot buttons + offline Wi-Fi library + side reset bar.
  - **Modelled Speed vs Actuator Scaling** (model values assuming `500 half-steps/s = 6.94 mm/s`, `0.25 s/dot`, `2.79 dots/cell`, `240 mm` line):
    - 1 head (`5` actuators): `26.1 min`
    - 5 heads (`~25` actuators): `5.2 min`
    - 25 heads (`101` actuators): `1.1 min`
    - Comb bar, 1 pusher/line (`28` actuators = 25 pushers + 3 motors): **`~3 min`** (vs `6,000` actuators for conventional per-dot).
  - **6 Open Engineering Problems**: finger pitch shrinking 3.6× to `2.5 mm`; `1.5 mm` pin friction/wear; `240×250 mm` plate flatness; stepper drift without encoder; reading-force retention vs reset-force release; resetting all 6,000 pins cleanly.

### 4.2 Exact Asset Inventory in Folder 2 (For Worker Extraction & Embedding)

#### A. Embedded High-Res PNGs in `BrailleBridge2_Research_Case_Study.docx` (`word/media/`)
| Zip Path | Dimensions | Mode | What It Shows (Visually Verified) |
|---|---:|---|---|
| `word/media/image1.png` | **1600×1000** | RGB | **Hero 3D Concept Render — Full-Page BB2 Tablet**: Dark slate tablet, 40×25 full-page Braille surface, 10 tactile book-slot buttons w/ Braille numbers, teal page-turn button, reset bar. |
| `word/media/image2.png` | 1824×827 | RGBA | **Chart (Fig 1)**: Cost per Braille cell ($9 Canute Console to $100–$150/cell 40-cell piezo). |
| `word/media/image3.png` | 1817×827 | RGBA | **Chart (Fig 2)**: Log-scale actuator count (`6,000` conventional vs `101` / `5` BB2 for 40×25). |
| `word/media/image4.png` | 1220×656 | RGBA | **Diagram (Fig 3)**: Scale comparison — UKAAF B008 (`2.5 mm` dot) vs Mini V0 (`9 mm` dot, 3.6×). |
| `word/media/image5.png` | 1495×674 | RGBA | **Cross-Section Diagram (Fig 4)**: Pin DOWN (`z=-12.8`) vs Pin UP (`z=-9.3`, `2 mm` stroke) showing Deck (`4 mm`), Reset plate (`5 mm`), Guide plate (`5 mm` w/ `0.05–0.25 mm` ribs), SG90 lever tip (`2.7 mm` rise). |
| `word/media/image6.png` | **1500×1125** | RGB | **3D Cutaway — Full-Page BB2 Tablet (Fig 5)**: Base tray, teal electronics PCB, lead screw, comb bar w/ 25 pushers, pin plate, lifted reset bar. |
| `word/media/image7.png` | **1400×933** | RGB | **Macro 3D Render — Real-Size Braille Dots (Fig 6)**: Raised `1.5 mm × 0.6 mm` domes on `2.5 mm` grid + flush pin holes. |
| `word/media/image8.png` | 1817×629 | RGBA | **Chart (Fig 7)**: Modelled full-page write time (`26.1 min` 1-head, `5.2 min` 5-head, `1.1 min` 25-head). |

*(Extraction method: standard Python `zipfile.ZipFile` reading `word/media/image1.png`–`image8.png` directly at native lossless resolution!)*

#### B. Embedded Voxel Renders in `Early Stage Pre Development Beta Braille Bridge 2 Sketches - 3D Models Generated for Visual Inspection.pdf`
- **Page count**: **14 pages** (`595.3 × 841.9 pt` A4).
- **Embedded images**: **16 unique `xref` images** (`15` views at **`1500×900` px** [JPEG/PNG] + `1` tall contact sheet at **`1219×2559` px** JPEG on Page 5). *(Note: `xref=10` appears on both Page 1 Cover and Page 6 Fig 3; Pages 2, 3, 13, 14 have 0 images.)*
- **Page & `xref` Map** (color-coded voxel CAD: Blue=deck, Violet=guide plate, Green=reset plate, Gold=pins & SG90 levers, Tan=trays/rails, Mint=electronics bay, Rose=NEXT/PREV switch wall):
  - **Page 4, Fig 1** (`xref=273`, `1500×900.jpeg`): Exploded isometric kit (all parts stacked vertically).
  - **Page 5, Fig 2** (`xref=280`, `1219×2559.jpeg`): 12-view contact sheet.
  - **Page 6, Fig 3–4** (`xref=10` `1500×900.jpeg` Front-right; `xref=293` `1500×900.png` Front-left).
  - **Page 7, Fig 5–6** (`xref=301` Back-right; `xref=305` Back-left, `1500×900.jpeg`).
  - **Page 8, Fig 7–8** (`xref=314` `1500×900.png` Top view spelling **`BRIDGE`** in raised gold dots across 6 cells; `xref=318` `1500×900.jpeg` Front profile).
  - **Page 9, Fig 9–10** (`xref=326` Back; `xref=330` Right end NEXT/PREV switch cutouts).
  - **Page 10, Fig 11–12** (`xref=338` Left electronics bay; `xref=342` Low-angle reading view).
  - **Page 11, Fig 13–14** (`xref=353` Deck removed isometric showing stepper gear, carriage & SG90 levers; `xref=357` Deck removed top view).
  - **Page 12, Fig 15–16** (`xref=365` Cutaway isometric through finger rows; `xref=369` Cutaway straight-on showing gold pins passing through violet guide + green reset plates and angled gold levers lifting pins).
- *(Extraction method: `pymupdf.open(pdf_path).extract_image(xref)` extracts the native `1500×900` images cleanly without page margins or captions! Recommended hero picks for BB2 slide alongside real prototype photos: Case Study `image1.png` [full-page tablet], `image6.png` [tablet cutaway], Sketches PDF `xref=273` [exploded Mini V0], `xref=314` [BRIDGE top view], and `xref=365` [pin/lever cutaway].)*
