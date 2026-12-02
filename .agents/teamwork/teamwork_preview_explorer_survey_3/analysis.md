# Survey Explorer 3 — Detailed Analysis Report

## 1. BrailleBridge 2 Complete Engineering Archive (`C:\Projects\BrailleBridge2\BrailleBridge_Everything\`)

### 1.1 Directory & File Inventory
Top-level contents (`7` subdirectories, `6` files; `102+` files total):
- `START_HERE.txt` (`1,398` bytes) — Quick-start overview of folders 1–5 and early-stage disclaimer.
- `PRINT_GUIDE.md` (`14,642` bytes) — Elegoo CC2 (`0.2 mm` nozzle, `250 × 250 mm` bed, PLA) print order and per-part slicer settings for all `17` printable parts.
- `Braille Bridge CAD.html` (`5,475,818` bytes) — Standalone `three.js` interactive 3D CAD workbench HTML viewer.
- `crop_motor.jpg`, `crop_servos.jpg`, `crop_servo_tilted.jpg` — Physical Mini V0 prototype photographs.
- `1_OpenSCAD_models/` — `17` parametric `.scad` files (`pin.scad`, `friction_block.scad`, `guide_plate.scad`, `reset_plate.scad`, `deck_box.scad`, `lever.scad`, `crank.scad`, `reset_bracket.scad`, `tray_l.scad`, `tray_r.scad`, `bay.scad`, `joiner.scad`, `beam.scad`, `end_wall.scad`, `pinion.scad`, `carriage.scad`, `motor_lid.scad`), `params.scad` (master parameter file with render-time `assert` checks), `kit_params.scad`, `assembly.scad`, `components.scad`, `lib.scad`, `reprint_plate.scad`, `export_all.sh`, `export_all.ps1`, `PARTS.md`, `PRINT_GUIDE.md`, `README.md`, `.csg` checks, and `FIXED BEAM/` (`8` beam `.stl` variants).
- `STL/` — `26` files (`bay.stl`, `beam.stl`, `carriage.stl`, `crank.stl`, `deck_box.stl`, `end_wall.stl`, `friction_block.stl`, `guide_plate.stl`, `joiner.stl`, `lever.stl`, `lever_single.stl`, `lever.3mf`, `motor_lid.stl`, `pin.stl`, `pinion.stl`, `reprint_plate.stl`, `reprint_plate_core.stl`, `reprint_plate_all.stl`, `reprint_plate_all.3mf`, `reset_bracket.stl`, `reset_plate.stl`, `tray_l.stl`, `tray_r.stl`, `SET1.zip`, `SET2.zip`, `SET3.zip`).
- `2_Firmware_and_Console/` — `BrailleBridge_Firmware_and_Console/` containing `README.md`, `BrailleBridgeFirmware/BrailleBridgeFirmware.ino` (`504` lines, `v1.0.0`), `bb_core.h` (`94` lines, hardware-independent C++ logic), `app_html.h`, and `app/braille_bridge_console.html`.
- `3_Picture_Book/dottys_reading_box.html` (`65,940` bytes) — Illustrated step-by-step build guide.
- `4_Console_Page/braille_bridge_console.html` (`41,469` bytes) — Single-file browser control console & UEB Grade 1 encoder (runs simulator offline; real console served at `http://192.168.4.1`).
- `5_Design_Document/braille_bridge_2_mini_v0.html` (`35,914` bytes) — Engineering notebook design document for Mini V0.
- `docs/` — Contains:
  - `BrailleBridge2_Technical_Specification.docx` (`1,261,358` bytes) & `.pdf` (`1,223,458` bytes)
  - `BrailleBridge2_Research_Case_Study.docx` (`988,781` bytes) & `.pdf` (`1,159,341` bytes)
  - `Early Stage Pre Development Beta Braille Bridge 2 Sketches - 3D Models Generated for Visual Inspection.docx` (`1,835,577` bytes) & `.pdf` (`1,390,023` bytes)
  - `INDO VER/` (`BrailleBridge2_Research_Case_Study.docx`, `BrailleBridge2_Technical_Specification.docx`)

### 1.2 Prototype Photos — Exact Paths, Dimensions & Visual Inspection
| File Path | Pixel Dimensions | File Size | Visual Contents & Deck Usage Notes |
|---|---|---|---|
| `C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_motor.jpg` | `396 × 457` px (JPEG) | `26,263` bytes | Hand holding a `28BYJ-48` stepper motor with a grey 3D-printed 12-tooth pinion on its brass double-D shaft above the white 3D-printed carriage's circular motor bay cutout. **Note:** Top ~30% is a cropped sliver of an adjacent photo above a seam; crop cleanly or mask when placing on slide. |
| `C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_servos.jpg` | `396 × 457` px (JPEG) | `23,742` bytes | Three blue translucent `SG90` micro servos seated side-by-side in the staggered white 3D-printed staircase pockets of the carriage, next to the square stepper motor bay with circular bottom cutout. Cleanest shot of the 3-servo staircase; minor white border strip along the very top edge. |
| `C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_servo_tilted.jpg` | `324 × 914` px (JPEG) | `44,165` bytes | Tall vertical collage strip showing two stacked close-up views of a single `SG90` servo fitted into a white 3D-printed carriage pocket (top: angled view; bottom: upright seated view with wire leads), plus a narrow left-edge sliver of another photo. Best split into individual clean crops if used. |

No other `.png`/`.jpg`/`.webp`/`.svg` image files exist directly in `BrailleBridge_Everything` (though `BrailleBridge2_Technical_Specification.docx` embeds 8 internal Matplotlib/CAD diagrams `image1.png`–`image8.png`).

### 1.3 Verified BrailleBridge 2 Mini V0 Engineering Specifications
Extracted from `params.scad`, `bb_core.h`, `BrailleBridgeFirmware.ino`, `5_Design_Document\braille_bridge_2_mini_v0.html`, `docs\BrailleBridge2_Technical_Specification.docx`, and `docs\BrailleBridge2_Research_Case_Study.docx`:
- **Display Format**: `6` Braille cells × `1` line = `36` passive 3D-printed plastic pins (`12` columns × `3` rows).
- **Prototype Scale vs. Standard Braille**: `9.0 mm` dot pitch, `26.0 mm` cell pitch (`COL_X = [0, 9, 26, 35, 52, 61, 78, 87, 104, 113, 130, 139]`, `ROW_Y = [0, 9, 18]`) — **~3.6× standard Braille** (UKAAF B008 standard: `2.5 mm` dot pitch, `6.0 mm` cell pitch, `10.0 mm` line spacing, `~0.5 mm` dot height). Outer enclosure footprint: `~293 × 113 × 53 mm` (`5.3 cm` tall).
- **Power-Free Tactile Memory (Pin Stack)**:
  - Pin shaft `4.0 mm` dia, collar `5.6 mm` dia × `1.5 mm` thick, total length `20.8 mm` (`3.0 mm` protrudes below guide plate).
  - Three stacked plates: Top plate `4.0 mm` (`4.5 mm` holes), Reset plate `5.0 mm` (`4.7 mm` holes, `0.3 mm` parked gap), Guide plate `5.0 mm` (`4.0 mm` channels with friction ribs at `0.05–0.25 mm` test radial interference).
  - Hard geometric stops define an exact `2.0 mm` raised dot stroke (`Z_COLLAR_TOP_UP = -9.3` against reset plate; `Z_COLLAR_TOP_DOWN = -11.3` on guide plate). Friction holds pin state with zero holding power.
- **5 Actuators for 36 Pins**:
  1. `3×` **SG90 servos** (carriage writer head, 1 per dot row): `18.0 mm` printed levers resting at `25.33°`; `9.97°` command swing yields `2.70 mm` vertical tip lift (`0.5 mm` clearance + `2.0 mm` stroke + `0.2 mm` margin; geometric collision limit `11.74°`). Because SG90 width (`12.2 mm`) exceeds row pitch (`9.0 mm`), servos sit in a staggered staircase at `12.5 mm` X-pitch (`TIP_DX = [-15.3576, -2.8576, +9.6424] mm`). Zero of 36 stops coincide (min stop spacing `1.000 mm`), so **only 1 servo actuates at a time** (`1.2 A` peak vs `3.4 A` all-stalled on `5 V` rail with `1000 µF` surge capacitor).
  2. `1×` **MG90S servo** (fixed rear reset drive): `6 mm` crank turning `19.5°` presses the `5 mm` reset plate down `~2 mm` (`350 ms` dwell) to flush all 36 pins simultaneously (`19 N` derated force vs `9–18 N` estimated across 36 pins at `0.25–0.5 N`/pin).
  3. `1×` **28BYJ-48 stepper + ULN2003 driver** (carriage drive): Rides on the carriage along a fixed `176 mm` rack using a `12`-tooth, `1.5`-module pinion (`18 mm` pitch dia, `56.55 mm/rev`, `4,075.77` half-steps/rev = `72.0754` half-steps/mm, `13.9 µm`/half-step). `164 mm` travel (`-9.64` to `+154.36 mm`). No limit switch—homes by driving slowly against the left wall stop. `500 µs` timer interrupt ramps `250–500` half-steps/s (`9.4 mm/s` at 10 RPM in design doc; `6.94 mm/s` at `500` half-steps/s in firmware/case study).
- **Control & Transport**:
  - `ESP32` 30-pin Dev Module running Arduino-ESP32 `v1.0.0`, FreeRTOS worker task on Core 1, Wi-Fi SoftAP (`"BrailleBridge"`, `http://192.168.4.1`, `braillebridge.local`), REST API (`/api/doc`, `/api/page`, `/api/refresh`, `/api/status`, `/api/config`, `/api/jog`, `/api/pulse`), and embedded single-file UEB Grade 1 browser console (`4_Console_Page/braille_bridge_console.html`).
  - *Doc discrepancy noted*: `braille_bridge_2_mini_v0.html` mentions Nordic UART BLE and NEXT/PREV on GPIO `16/17`, whereas actual `BrailleBridgeFirmware.ino` (lines 24–44) implements **Wi-Fi AP + REST** (no BLE) and sets `PIN_NEXT = 13`, `PIN_PREV = 12` (while `Technical_Specification.docx` Sec. 8 still lists GPIO `16, 17`).
- **Computed Timing & Full-Page Scaling Model** (calculated, not stopwatch-measured):
  - Mini V0: `"bridge"` (`17` dots) = `33.0 s`; worst-case `36` dots = `43.1 s`; reset alone = `1.4 s` (`25–35 s` design estimate). Alternating bidirectional sweep avoids empty return passes.
  - Full-page `40×25` (`1,000` cells / `6,000` dots, `240 mm` line, avg `2.79` dots/cell): `1` head (`5` actuators) = `26.1 min`; `5` heads (`~25` actuators) = `5.2 min`; `25` heads / 1 per line (`101` actuators) = `1.1 min` (vs `6,000` actuators conventional).

### 1.4 Honest R&D / Verification Stage (Verified vs. Theoretical / Open)
Synthesizing `START_HERE.txt`, `README.md`, `BrailleBridge2_Technical_Specification.docx` (Sec. 1, 9, 11), `BrailleBridge2_Research_Case_Study.docx` (Sec. 3, 4, 8, 9), and `crop_*.jpg`:
- **Verified / Built**:
  1. Master parametric CAD (`17` `.scad` parts + `26` `.stl`/`.3mf` files) with `params.scad` geometric `assert` checks.
  2. PC unit tests on `bb_core.h` pass: `17` stops for `"bridge"`, `36` distinct stops with `1.000 mm` minimum spacing, `14.66 s` simulated `100 mm` stepper move, valid half-step coil patterns, `2.700 mm` lever lift, and browser console tested against simulator/mock server.
  3. **Early-stage physical hardware prototype (Mini V0) is 3D-printed and assembled at bench level** (evidenced by `Technical_Specification.docx` Sec. 11 *"prototype is built and working at an early stage"* and physical photos `crop_motor.jpg`, `crop_servos.jpg`, `crop_servo_tilted.jpg` showing printed carriage, pinion, 3× SG90 staircase, and 28BYJ-48 fit).
- **NOT Yet Verified / Theoretical / Open Items** (must be framed honestly on BB2 slide & Q&A):
  1. **No quantitative bench measurements recorded yet** for: pin retention force (`0.3 N+` target vs reset plate `19 N` limit), dot-height repeatability over `1,000` writes, long-run stepper drift without limit switch, or actual stopwatch page time vs `33.0–43.1 s` model.
  2. **Scale is 3.6× real Braille** (`9 mm` dot pitch vs `2.5 mm` standard); miniaturization to `1×` (`~1.5 mm` pins, `0.5 mm` stroke, `240 × 250 mm` plate flatness, thinner fingers) is an open engineering challenge.
  3. **UEB Grade 1 only** in Mini V0 console; Bangla Braille support is a planned next step.
  4. **No blind-reader evaluation** conducted yet on Mini V0 (unlike BB1, which IS field-validated at BERDO & Dhaka University/Sightsavers).

---

## 2. Windows Toolchain Readiness Audit (Read-Only)

### 2.1 Python & Package Status
- **System Python (PATH default)**: `Python 3.10.0` (`C:\Program Files\Python310\python.exe`), `pip 26.2.1`
- **Secondary Python**: `Python 3.13.7` (`C:\Users\Samin Yeasar\AppData\Local\Programs\Python\Python313\python.exe`), plus KiCad 10.0 embedded Python and `uv 0.8.4`.

| Package | Python 3.10.0 | Python 3.13.7 | Role / Impact |
|---|---|---|---|
| `python-docx` | **OK (`1.2.0`)** | MISSING | Ready to build `.docx` deliverables |
| `PyMuPDF` (`pymupdf`/`fitz`) | **OK (`1.28.2`)** | MISSING | Ready to render PDF pages to high-res PNGs (replaces `pdftoppm`) |
| `Pillow` (`PIL`) | **OK (`12.2.0`)** | OK | Ready for image cropping/inspection/compositing |
| `matplotlib` | **OK (`3.10.5`)** | MISSING | Ready for crisp data charts & engineering diagrams |
| `win32com.client` (`pywin32`) | **OK (installed)** | OK | Installed, but Office COM hangs in agent shell (see 2.2) |
| `python-pptx` | **MISSING** | MISSING | **Must install** (`pip install python-pptx`) to build `.pptx` |
| `openpyxl` | **MISSING** | MISSING | **Must install** (`pip install openpyxl`) to build `.xlsx` |
| `reportlab` | **MISSING** | MISSING | Optional (`pip install reportlab`), or use Chrome headless HTML->PDF |
| `pdf2image` | MISSING | MISSING | Not needed (`PyMuPDF` already handles PDF->PNG without Poppler) |
| `cairosvg` | MISSING | MISSING | Missing (can render SVG via Chrome headless or `matplotlib`/PIL PNG) |
| `weasyprint` | MISSING (`libgobject-2.0-0` DLL missing) | MISSING | **Do not use** on Windows; GTK3 runtime absent |
| `playwright` | MISSING | MISSING | Not needed; Google Chrome headless CLI is directly available |
| `comtypes` | MISSING | MISSING | Not needed |

### 2.2 CLI Tools & Desktop Automation Status
| Tool / Binary | Availability | Verified Behavior |
|---|---|---|
| **Google Chrome** (`158.0.8127.37`) | **INSTALLED** (`C:\Program Files\Google\Chrome\Application\chrome.exe`) | **Verified working** with `--headless=new --disable-gpu --no-sandbox` |
| **Node.js / npm / npx** | **INSTALLED** (`v24.1.0`, `C:\Program Files\nodejs\node.EXE`) | Working (`npm list -g` slow/hung, avoid global npm queries) |
| **uv** | **INSTALLED** (`0.8.4`) | Working |
| **LibreOffice (`soffice`)** | **NOT INSTALLED** | Absent from PATH and `Program Files` |
| **Poppler (`pdftoppm`, `pdftotext`)** | **NOT INSTALLED** | Absent (use `PyMuPDF` instead) |
| **Microsoft Office 16** (`POWERPNT.EXE`, `WINWORD.EXE`, `EXCEL.EXE`, `16.0.20625.20142`) | **INSTALLED**, ProgIDs registered | **COM automation (`DispatchEx`) timed out after 6–8s** in headless agent session |
| `msedge`, `wkhtmltopdf`, `pandoc` | **NOT INSTALLED** | Absent |

### 2.3 Verified Export & Rendering Pipeline Recommendations
1. **Before building deliverables**, run `pip install python-pptx openpyxl` (and optionally `reportlab`) in Python 3.10.
2. **PPTX -> PDF Conversion Gap**: Because **neither LibreOffice (`soffice`) nor working PowerPoint COM** is available in headless agent execution, `.pptx` cannot be directly converted to `.pdf` by CLI/COM without installing LibreOffice or running PowerPoint interactively.
   - **Recommended Dual-Source Synced Pipeline**: Build the editable `.pptx` via `python-pptx` AND build the standalone interactive `.html` deck with identical 16:9 (`13.333in × 7.5in`) geometry, typography, assets, and charts, then export the `.pdf` deck via **Google Chrome `--headless=new --disable-gpu --no-sandbox --print-to-pdf`** (with `@page { size: 13.333in 7.5in; margin: 0; }`). (And if strict `.pptx`-rendered PDF parity is required, ask user/build step to either install LibreOffice or trigger PowerPoint "Export as PDF" interactively.)
3. **DOCX & XLSX -> PDF**: Build `.docx` (`python-docx`) and `.xlsx` (`openpyxl`), and generate matching print-layout `.pdf` counterparts via **Chrome headless `--print-to-pdf`** from clean print-CSS HTML (or `reportlab`).
4. **PDF -> High-Res PNG Visual QA**: Use **`PyMuPDF` (`import pymupdf`)** (`page.get_pixmap(dpi=200)`) — zero external Poppler dependency, verified installed (`1.28.2`).

---

## 3. APICTA Judging Criteria & External Stats Audit

### 3.1 APICTA Judging Criteria (Verified via `apicta.org` / `apicta.org.bd`)
- **Inclusions & Community Services (HC-IC)**: Market Potential **30%**, Uniqueness **25%**, Functionalities & Features **25%**, Quality & Application of Technology **20%**.
- **Student Category (HC-S)** *(Senior/Tertiary Student tracks)*: Quality **30%** (Content & Standard 60%, Stability & Reliability 40%), Presentation **25%** (Organization 50%, Enquiries 50%), Uniqueness **15%**, Proof of Concept **15%**, Functionalities & Features **15%**.
- **Member Economy Note**: APICTA officially lists ~17 member economies (`Australia, Bangladesh, Brunei Darussalam, China, Chinese Taipei, Hong Kong, Indonesia, Japan, Macao, Malaysia, Myanmar, Nepal, Pakistan, Singapore, Sri Lanka, Thailand, Vietnam`). The user's **22-country** scope expands this to include India, Philippines, Cambodia, Laos, South Korea, and New Zealand (excluding Macao unless added).

### 3.2 External Statistics Already Cited in Repository vs. Lookup Needed
- **Already Cited in Local Docs (`BrailleBridge2_Research_Case_Study.docx` & `braillebridge.txt`)**:
  - `>= 2.2 billion` people with vision impairment (`>= 1 billion` preventable/unaddressed) — *WHO World Report on Vision (2019)*.
  - `43.3 million` blind globally (2020); `~11.9 million` blind in South Asia (2020) — *GBD Vision Loss Expert Group (Lancet Global Health, PMC7820390)*.
  - `~1.0%` adults 40+ blind in Bangladesh — *BMJ Open 2022 (2013 survey, PMC8977819)*; `4.62M (2.8%)` people with disabilities in Bangladesh — *BBS survey via TBS News*; `9,504` Braille textbooks distributed (2020) — *Prothom Alo*; WIPO Accessible Books Consortium & Marrakesh Treaty; UKAAF B008 Braille standard; UNESCO *World Braille Usage* (3rd ed., 2013).
  - Commercial list prices: Orbit Reader 20 (`$799`), Chameleon 20 (`$1,295`), Mantis Q40 (`$1,995`), Orbit Slate 340 (`$3,995`), Canute 360 (`~£2,495`), 40-cell piezo (`$4,000–$6,000`), Perkins Brailler (`$700–$800` in brochure — verify current list price `$900–$1,095` if quoting 2025/2026 Perkins pricing).
- **Exact Metrics Requiring Authoritative Web Lookup (IAPB Vision Atlas / WHO / UNESCO / World Bank)** for the **22 Asia-Pacific Countries Sheet** (`R3`) and **Problem Slide**:
  1. **Country-level blindness & MSVI counts + prevalence (%)** for all 22 economies from **IAPB Vision Atlas (VLEG/GBD 2020)** (`visionatlas.iapb.org`), plus total population.
  2. **Braille script & code mapping** per country from **UNESCO / Perkins / ICEVI *World Braille Usage* (3rd ed.)** (UEB, Bharati Braille variants, Indonesian/Malay, Thai, Vietnamese, Sinhala, Urdu, Nepali, Filipino, Chinese Mandarin/Cantonese, Taiwanese, Burmese, Khmer, Lao, Japanese, Korean Hangul) mapped to BB1 `BrailleEntry` 6-bit firmware dictionary readiness.
  3. **WIPO Marrakesh Treaty ratification status** & **local blind NGO / Ministry partner targets** per country.
  4. **Primary-source verification** of US Braille literacy/employment stat (currently cited via Wikipedia `[8]` in Case Study — verify against NFB *The Braille Literacy Crisis in America* / AFB before putting on Slide 2/Problem slide).
  5. **Power & voltage standards** (`220–240 V` vs `100–120 V`, plug/grid reliability) mapped to BB1 Wiring Board v4 `JP1`/`J5` USB-5V / Li-ion battery adaptability.
