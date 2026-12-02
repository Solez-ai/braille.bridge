# Task Assignment — Milestone M1 Sub-Orchestrator (`sub_orch_m1`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\sub_orch_m1`
- **Parent Orchestrator**: `c7ac0ea3-7af9-4c71-8786-289d601f703f` (`teamwork_preview_orchestrator_1`)
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md`
- **Project Scope Document**: `c:\Projects\braile_bridge\PROJECT.md`
- **Survey Reports to Read**:
  - `c:\Projects\braile_bridge\.agents\teamwork\teamwork_preview_explorer_survey_1\analysis.md`
  - `c:\Projects\braile_bridge\.agents\teamwork\teamwork_preview_explorer_survey_2\analysis.md`
  - `c:\Projects\braile_bridge\.agents\teamwork\teamwork_preview_explorer_survey_3\analysis.md`

## Milestone M1 Scope: Research & Clean Canonical Asset/Data Bundle
Produce two verified foundational outputs inside `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\`:
1. **`_build\canonical_data.json`**:
   - Reconciled verified specs from Surveys 1–3 (BB1 hardware, PCB v4 `66×52×1.2 mm` / `71` pins / `0` ERC/DRC / `J5` & `JP1`, firmware decode-on-release `15 ms` debounce `100+ WPM`, Hamming distance `51` pairs computed & verified directly from `braile.ino`, multi-ESP32 `BrailleBridge 2` & `BrailleBridge 3`, Buy-to-Give `$30`/`$28.50`/`$15`/`$10.50`/`$200` Sponsor-a-Classroom/Y1–Y3 table, competitor pricing with `$56,850` for 30× SMART Brailler, BERDO & DU/Sightsavers facts, BB2 Mini V0 honest R&D stage + full-page 3D concept).
   - **Authoritative Web Research (Zero Fabricated Metrics)** for:
     - All **22 Asia-Pacific economies** (`Bangladesh, India, Indonesia, Malaysia, Thailand, Vietnam, Sri Lanka, Pakistan, Nepal, Philippines, China, Hong Kong, Taiwan, Singapore, Brunei, Myanmar, Cambodia, Laos, Japan, South Korea, Australia, New Zealand`): real cited population, vision impairment / blindness prevalence & counts from **IAPB Vision Atlas (VLEG/GBD 2020)** / **WHO** / national surveys with exact citation URLs/reports; official **UNESCO *World Braille Usage*** script mapping + BB1 `BrailleEntry` compatibility notes; **WIPO Marrakesh Treaty** status; national mains voltage & BB1 PCB v4 `JP1`/`J5` battery adaptability; real local blind NGO / Ministry partner target.
     - Primary-source verification of US NFB/AFB Braille literacy & employment statistics (to avoid relying solely on a Wikipedia secondary link).
2. **`_build\assets\`** & **Toolchain Readiness**:
   - Install `python-pptx`, `openpyxl`, and `reportlab` in Python 3.10.0 (`pip install python-pptx openpyxl reportlab`) and verify imports.
   - Stage clean assets:
     - `logos/` (official BrailleBridge logos; BERDO, DU, Sightsavers logos isolated in `logos/partners/` with strict metadata tag so M3 never places them outside Slide 10 / A7).
     - `bb1/` (`hero-device.png`, `device-top-refined.png`, `shot-01/02/04/06/08/09/10`).
     - `pcb/` (`view_iso_3d.png`, `view_top_3d.png`, `view_bottom_3d.png`, `view_esp32_3d.png`, `view_top_2d.png`, plus high-res PNG render of `bb1_wiring_board_v4.svg` if useful).
     - `field/` (`BERDO\` & `DU\` photos — MUST re-save `{A1BDCE99-11C5-469B-898C-038332B79CE4}.png` as valid PNG/JPEG matching its extension!).
     - `desktop/` (`light_student.png`, `light_teacher.png`, `light_exports.png`, `light_learn.png`).
     - `bb2/` (extracted `word/media/image1..8.png` from `BrailleBridge2_Research_Case_Study.docx`, extracted PDF `xref=273, 314, 353, 365, 369` from Folder 2 Sketches PDF, AND cleanly cropped `crop_motor.jpg`, `crop_servos.jpg`, `crop_servo_tilted.jpg` removing collage seams/borders!).
     - `charts/` (clean Matplotlib charts styled in `#001242`, `#FAF6F0`, `#FF7315` for: Cost vs Competitors, Buy-to-Give Surplus & 3-Year Impact Growth, 6-bit Hamming Distance / Code Space, and BB2 Actuator/Time Scaling).

Follow the Project Pattern iteration loop (Explorer/Spec Miner → Worker → Reviewer → Challenger → Forensic Auditor → Gate) and send your completion report + `handoff.md` path to parent `c7ac0ea3-7af9-4c71-8786-289d601f703f`.
