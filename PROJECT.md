# Project: BrailleBridge APICTA Championship Package

## Architecture
A multi-format, citation-verified APICTA international judging package for **BrailleBridge (BB1)** and its R&D roadmap **BrailleBridge 2 (BB2)**, driven from a single verified canonical data ledger (`_build/canonical_data.json`) and curated asset bank (`_build/assets/`) so all deliverables share identical verified numbers, honest prototype stage boundaries, official brand tokens (`#001242`, `#FAF6F0`/`#FFFDF9`, `#FF7315`), and exact Slide/Appendix IDs.

- **Verified Source Repositories**:
  1. `c:\Projects\braile_bridge\website\` (`style.css`, `index.html`, `llms.txt`, `assets\logo\`, `assets\images\`, `assets\pcb\`, `newsection\BERDO\`, `newsection\DU\`)
  2. `C:\Users\Samin Yeasar\.gemini\antigravity\brain\892defb0-e231-43c2-8bb9-8fd64cc35d5d\light_*.png` (`light_student.png`, `light_teacher.png`, `light_exports.png`, `light_learn.png`)
  3. `c:\Projects\braile_bridge\braile\braile.ino`, `BBKeyboard.cpp`, `braile_bridge_2\`, `braile_bridge_3\`, `braille-desktop\` (`main.py`, `relay.py`, `protocol.py`, `dist\BrailleBridge_v12.exe`), `hardware\bb1_wiring_board_v4\` (`FINAL_REPORT_v4.md`, `exports\bb1_wiring_board_v4_pins.csv`)
  4. `c:\Projects\braile_bridge\Indonesia Version Docs\1\` (`BrailleBridge_Technical_Documentation.docx`, `BrailleBridge_Comparison.docx`, `BrailleBridge_Engineering_Design_Choices.docx`, `BrailleBridge_Research_Paper_with_Contents.docx`)
  5. `C:\Users\Samin Yeasar\Downloads\BrailleBridge_Business_Model.docx`
  6. `c:\Projects\braile_bridge\Indonesia Version Docs\2\` (`BrailleBridge2_Research_Case_Study.docx`, `Early Stage Pre Development Beta Braille Bridge 2 Sketches - 3D Models Generated for Visual Inspection.pdf`)
  7. `C:\Projects\BrailleBridge2\BrailleBridge_Everything\` (`START_HERE.txt`, `5_Design_Document\braille_bridge_2_mini_v0.html`, `docs\BrailleBridge2_Technical_Specification.docx`, `crop_motor.jpg`, `crop_servos.jpg`, `crop_servo_tilted.jpg`)

- **Authoritative Truth Reconciliations (Mandatory Across All Deliverables)**:
  1. **Firmware Timing**: Shipped BB1 firmware uses **decode-on-release (`DEFAULT_WINDOW_MS = 0`, `15 ms` debounce, `100+ WPM` peak / `40–70 WPM` sustained)** — NEVER quote the retired `180 ms` window or `~52 WPM` cap as current specs.
  2. **PCB v4 Pinout**: `D1=14, D2=12, D3=13, D4=27, D5=26, D6=25, SPACE=33, SHIFT=32`; `J2.19=VIN`; `J5=[1:VIN, 2:GND, 3:VOUT, 4:EN(NC)]`; `JP1=[1-2 AA direct <=6.5V, 2-3 5V module 3-16V]`; `66.0×52.0×1.2 mm`, `71` connector/component pins, `15` nets, `31` vias, `0` ERC/DRC/parity errors.
  3. **Financials**: `Business_Model.docx` primary model (`$30` list / `$28.50` realized avg, `~$12` parts / `$15` landed cost, `70%` of *surplus* = `$10.50` Impact Fund at `$30`, `$20` free rural unit cost, Y1–Y3 `500/2,000/5,000` sold → `236/945/2,362` free units, `$200` Sponsor-a-Classroom 10-pack at `$0` team margin).
  4. **Competition**: `30 × Perkins SMART ($1,895)` = `$56,850` (not the `$44,850` typo in `Comparison.docx` line 131). License = `Apache 2.0` (per `Business_Model.docx` & `Research_Paper`).
  5. **Honest BB2 Stage**: Mini V0 (`6×1` cells = `36` passive friction-held pins, `5` actuators, `3.6×` scale = `9 mm` dot pitch, `ESP32` Wi-Fi AP `192.168.4.1`, `UEB Grade 1`) has an early R&D desk mechanism proof + passing PC unit tests, while quantitative bench metrics, Bangla, blind-reader trials, and `1×` (`40×25` tablet) miniaturization remain open R&D items.
  6. **Logo Isolation Rule**: BERDO, Dhaka University, and Sightsavers logos appear **ONLY on Slide 10 (Field Validation)** and optionally Appendix A7 — **NEVER** on Slides 1–9 or 11–15. Official BrailleBridge branding/logos appear consistently across the deck.
  7. **Slide Readability Rule**: Zero paragraphs (>2 consecutive sentences) on Slides 1–15; `<= 35` body words per main slide (excluding chart/diagram/table labels and tiny citation footers).
  8. **Plain Hand-Editable Deck & Transparent Asset Rule (2026-11-30T13:00:01Z)**: Plain, clean, hand-editable PowerPoint layout using official logos & `#001242` / `#FAF6F0` / `#FF7315` palette (no decorative boxes/cards/badges); **EVERY embedded image MUST be a transparent-background RGBA PNG**; **ZERO IRL BERDO/DU photos** and **ZERO BB2 motor/servo photos (`crop_motor`, `crop_servo_tilted`, `crop_servos`)**.

## Feature Inventory
| # | Feature | Description | Milestone | Source |
|---|---------|-------------|-----------|--------|
| 1 | Authoritative External Citations & 22-Country Dataset | Verified WHO/IAPB Vision Atlas/GBD/UNESCO/WIPO/NFB stats for Slide 2 and all 22 Asia-Pacific countries | M1 | ORIGINAL_REQUEST R2/R3 + Web |
| 2 | Toolchain & Clean Asset Bank | Install `python-pptx`/`openpyxl`/`reportlab`; extract Folder 2 BB2 renders (`image1..8`, PDF `xref`s); cleanly crop `crop_*.jpg`; convert `{A1BDCE99...}.png` safely; generate brand charts | M1 | ORIGINAL_REQUEST R1 + Survey 1–3 |
| 3 | Cited 22-Country Asia-Pacific Expansion Sheet | `.xlsx` (live formulas, 22 rows, zero blanks, scripts, `JP1/J5` power, NGOs, citations) + `.docx` + `.pdf` | M2 | ORIGINAL_REQUEST R3 |
| 4 | 15-Slide Main APICTA Deck | 15 editorial slides (`#001242`, `#FAF6F0`, `#FF7315`, `<=35` body words, zero >2-sentence paragraphs, strict partner logo isolation, BB2 dual assets) | M3 | ORIGINAL_REQUEST R1 |
| 5 | >=6 Hidden Q&A Appendix Slides | 7 deep-dive backup slides (`A1–A7`, Slides 16–22) after Slide 15 covering PCB v4, Hamming math, 22-country rollout, 3-yr financials, multi-ESP32 telemetry, BB2 mechanics, Field evidence | M3 | ORIGINAL_REQUEST R1 |
| 6 | Multi-Format Deck Export (`.pptx`, `.pdf`, `.html`) | Editable `.pptx` (with speaker notes), pixel-accurate 16:9 `.pdf` (via Chrome headless), standalone offline-ready interactive `.html` (with embedded assets & A1–A7 jump controls) | M3 | ORIGINAL_REQUEST R1 |
| 7 | 8:30–9:30 APICTA Script & Multi-ESP32 Demo Choreography | `.docx` + `.pdf` + synced `.pptx` speaker notes on all 15 main slides; `1,050–1,250` spoken words; `<=25s` story hook; live `BrailleBridge 2` & `BrailleBridge 3` + `BrailleBridge_v12.exe` choreography; Plan A/B/C fallbacks; 2-sentence close | M4 | ORIGINAL_REQUEST R2 |
| 8 | Top 20 Ruthless APICTA Judge Q&A Cheat Sheet | `.docx` + `.pdf` with 20 numbered questions, 1-sentence punchy answer, `<=4`-sentence evidence-backed answer, valid Appendix Slide ID (`A1–A7` / `Slide 16–22`), composure notes | M4 | ORIGINAL_REQUEST R4 |
| 9 | E2E Verification Suite & Independent Audits | Programmatic verifier (`E2E_Track`) + slide-by-slide high-res PNG visual audit + zero-fabrication Forensic Audit | E2E / M5 | ORIGINAL_REQUEST Acceptance |
| 10 | Final Package & Downloads Delivery | Clean package in `c:\Projects\braile_bridge\APICTA_Championship_Package` and exact deliverable mirror in `C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package` | M5 | ORIGINAL_REQUEST R5 |

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| M1 | Research & Clean Asset/Data Bundle | Web-verify external stats (22 APAC countries + NFB/AFB primary check), install `python-pptx`/`openpyxl`/`reportlab`, prepare transparent RGBA asset bank (`_build/assets_transparent/`) & charts | none | DONE (M1 + M1b 43 RGBA assets verified) |
| M2 | 22-Country Expansion Sheet | Build & verify `BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx`, `.docx`, and `.pdf` | M1 | DONE (`verify_xlsx.py` PASS, 233 formulas, 0 blanks) |
| M3 | 15-Slide Plain Deck + 7 Appendix Slides | Build & verify plain hand-editable `BrailleBridge_APICTA_Deck.pptx`, `.pdf`, and `.html` (22 slides total, transparent RGBA images, zero IRL/motor photos) | M1b, M2 | IN_PROGRESS (`worker_m3_deck_v2`) |
| E2E | Independent E2E Verification Suite | Update `_e2e_tests/` for mandatory RGBA transparency and zero IRL/motor photo exclusions + `TEST_READY.md` | M1 (for schema) | DONE (`test_writer_e2e_v2` 6/6 pytest PASS) |
| M4 | APICTA Pitch Script & Top 20 Judge Q&A | Build `BrailleBridge_APICTA_Pitch_Script_and_Demo.docx`/`.pdf`, sync speaker notes into `.pptx`, build `BrailleBridge_Top20_APICTA_Judge_QA.docx`/`.pdf` | M3 | PLANNED |
| M5 | Final E2E Gate, Visual PNG Audit, Forensic Audit & Delivery | Run full E2E suite, render all 22 PDF slides to PNGs for independent visual audit, run Forensic Auditor, clean & copy deliverables to Downloads | M2, M3, M4, E2E | PLANNED |

## Interface Contracts
### Canonical Data & Asset Contract (`M1` → `M2, M3, M4, E2E`)
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_data.json`: Single source of truth containing verified BB1 specs, PCB v4 specs, firmware timing, competitor pricing, Buy-to-Give financials, BB2 Mini V0 + Tablet R&D facts, BERDO/DU field validation facts, Slide 2 external citations, and all 22 Asia-Pacific country records with exact URLs/sources.
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets\`: Clean, format-verified, cropped PNG/JPEG assets (`logos/`, `bb1/`, `pcb/`, `field/`, `desktop/`, `bb2/`, `charts/`).

### Deck Slide ID Contract (`M3` → `M4, E2E`)
- Slides `1–15`: Main APICTA deck (`Slide 10` = Dedicated Field Validation with BERDO/DU/Sightsavers; `Slide 13` = BB2 R&D; `Slide 15` = Closing / Thank You).
- Slides `16–22`: Hidden Q&A Appendix (`A1` = Slide 16 PCB v4, `A2` = Slide 17 Chording/Hamming, `A3` = Slide 18 22-Country Rollout, `A4` = Slide 19 3-Yr Financials, `A5` = Slide 20 Multi-ESP32 Telemetry, `A6` = Slide 21 BB2 Mechanism, `A7` = Slide 22 Field Validation Backup).

## Code Layout (Deliverables Package)
- `c:\Projects\braile_bridge\APICTA_Championship_Package\` (ready-to-present deliverables at root, build scripts/staging neatly under `_build/` or cleaned before final delivery—note: keep final root clean with only ready-to-present files + optionally a clean `README_PACKAGE.md`, and keep `_build/` cleanly separated or archived outside Downloads so `C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package\` contains ONLY clean ready-to-present `.pptx`, `.pdf`, `.html`, `.xlsx`, `.docx` files):
  - `01_Presentation_Deck\BrailleBridge_APICTA_Deck.pptx`
  - `01_Presentation_Deck\BrailleBridge_APICTA_Deck.pdf`
  - `01_Presentation_Deck\BrailleBridge_APICTA_Deck.html`
  - `02_Pitch_Script_and_Demo\BrailleBridge_APICTA_Pitch_Script_and_Demo.docx`
  - `02_Pitch_Script_and_Demo\BrailleBridge_APICTA_Pitch_Script_and_Demo.pdf`
  - `03_AsiaPacific_Expansion\BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx`
  - `03_AsiaPacific_Expansion\BrailleBridge_22_Country_AsiaPacific_Expansion.docx`
  - `03_AsiaPacific_Expansion\BrailleBridge_22_Country_AsiaPacific_Expansion.pdf`
  - `04_Judge_QA_CheatSheet\BrailleBridge_Top20_APICTA_Judge_QA.docx`
  - `04_Judge_QA_CheatSheet\BrailleBridge_Top20_APICTA_Judge_QA.pdf`
- Mirror all ready-to-present files cleanly to `C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package\` (matching subfolder structure or flat—wait: preserving the exact clean 4-folder organization in both places makes it super easy for a presenter at APICTA!).
