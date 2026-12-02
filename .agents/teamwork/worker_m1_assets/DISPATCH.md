# Task Assignment — Worker M1 (`worker_m1_assets`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\worker_m1_assets`
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md`
- **Project Plan**: `c:\Projects\braile_bridge\PROJECT.md`
- **Survey References**:
  - `c:\Projects\braile_bridge\.agents\teamwork\teamwork_preview_explorer_survey_1\analysis.md`
  - `c:\Projects\braile_bridge\.agents\teamwork\teamwork_preview_explorer_survey_2\analysis.md`
  - `c:\Projects\braile_bridge\.agents\teamwork\teamwork_preview_explorer_survey_3\analysis.md`

## Objective
1. **Install Missing Python Packages**:
   Run `pip install python-pptx openpyxl reportlab` in Python 3.10.0 and verify imports (`pptx`, `openpyxl`, `reportlab`, `docx`, `pymupdf`, `PIL`, `matplotlib`).
2. **Stage Clean, Verified Asset Bank** under `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets\`:
   - `logos/` — copy official BrailleBridge logos (`logo-braille.png`, `logo-braille-on-orange.png`, `logo-wordmark.png`, `logo-wordmark-on-orange.png`, `logo-mark.png`, `logo-mark-orange.png`).
   - `logos/partners/` — copy `berdo-new-logo-Z-1.png`, `du-logo.webp` (also save PNG version `du-logo.png` for `python-pptx`!), `sightsavers-logo.png`, `একুশে_পদক.png`. (Strictly isolated for Slide 10 & optional A7!)
   - `bb1/` — copy `hero-device.png`, `device-top-refined.png`, `shot-01-front-switches.png`, `shot-02-angle-wedge.png`, `shot-04-iso-switches.png`, `shot-06-hinge-back.png`, `shot-08-top-switches.png`, `shot-09-bottom-bay.png`, `shot-10-side-profile.png`.
   - `pcb/` — copy `view_iso_3d.png`, `view_top_3d.png`, `view_bottom_3d.png`, `view_esp32_3d.png`, `view_top_2d.png`.
   - `field/` — copy BERDO (`MY PICS\`) and DU (`du-photo-*.png/jpg`) photos; **MUST re-save `{A1BDCE99-11C5-469B-898C-038332B79CE4}.png` as a genuine PNG (`berdo_banner_samin.png`)** via Pillow because the original has a JPEG header inside a `.png` extension!
   - `desktop/` — copy `light_student.png`, `light_teacher.png`, `light_exports.png`, `light_learn.png` from `C:\Users\Samin Yeasar\.gemini\antigravity\brain\892defb0-e231-43c2-8bb9-8fd64cc35d5d\`.
   - `bb2/` —
     - Extract `word/media/image1.png`–`image8.png` from `c:\Projects\braile_bridge\Indonesia Version Docs\2\BrailleBridge2_Research_Case_Study.docx` (keep clean filenames e.g. `bb2_tablet_hero.png`, `bb2_tablet_cutaway.png`, `bb2_macro_dots.png`, `bb2_pin_cross_section.png`, etc.).
     - Extract native `1500×900` voxel renders from `c:\Projects\braile_bridge\Indonesia Version Docs\2\Early Stage Pre Development Beta Braille Bridge 2 Sketches - 3D Models Generated for Visual Inspection.pdf` via `pymupdf` (`xref=273` exploded, `xref=314` BRIDGE top view, `xref=353` carriage/stepper/levers, `xref=365` cutaway iso, `xref=369` cutaway front) — convert all to clean `.png` for universal `python-pptx` compatibility!
     - Cleanly crop `C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_motor.jpg` (removing top ~30% seam), `crop_servos.jpg` (removing thin top white strip), and `crop_servo_tilted.jpg` (splitting cleanly into upper/lower views without left-edge collage sliver) into `bb2/proto_motor_clean.png`, `bb2/proto_servos_clean.png`, `bb2/proto_servo_tilted_clean.png`. Visually verify the cropped outputs with `view_file`!
   - `charts/` — Generate crisp 300 DPI Matplotlib charts (transparent/Warm Cream `#FAF6F0` / `#FFFDF9` backgrounds, Midnight Navy `#001242` & Bridge Orange `#FF7315` accents, zero overlapping labels, verified via `view_file`):
     1. `chart_cost_comparison.png`: BrailleBridge (`$12` parts / `$30` list) vs Orbit Writer (`$149`, phone req.), Orbit Reader 20 (`$799`), Perkins Classic (`$810`), Perkins SMART (`$1,895`), Mantis Q40 (`$1,995`), 40-Cell Piezo (`$4,000–$6,000`).
     2. `chart_class30_cost.png`: Class of 30 Exam Hall Cost (`$900` BB1 list / `$360` parts vs `$4,470` Orbit Writer+phones vs `$24,300` Perkins Classic vs `$56,850` Perkins SMART).
     3. `chart_buy_to_give_3yr.png`: 3-Year Buy-to-Give Impact (`Y1: 500 sold / 236 free`, `Y2: 2,000 sold / 945 free`, `Y3: 5,000 sold / 2,362 free`, `$70,875` cumulative Impact Fund).
     4. `chart_bb2_actuators.png`: Log-scale Actuator Reduction (`6,000` conventional 40×25 vs `101` 25-head vs `28` comb-bar vs `5` Mini V0).
3. **Assemble `_build\canonical_specs.json`**:
   - Compute and verify the 6-bit English Hamming-distance neighbor counts directly from `c:\Projects\braile_bridge\braile\braile.ino` (`51` Hamming-distance-1 pairs, `f,g,k,l,m,n,o,p,q` = 5 neighbors, `w` = 1 neighbor).
   - Store all reconciled verified numbers (BOM, PCB v4 71 pins / 0 ERC/DRC, firmware `15 ms` decode-on-release `100+ WPM`, multi-ESP32 MACs, BERDO & DU facts, Buy-to-Give unit economics, BB2 Mini V0 honest R&D stage) in `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_specs.json`.

Write `progress.md` (`Last visited:` UTC), `handoff.md`, and send summary + `handoff.md` path to orchestrator `c7ac0ea3-7af9-4c71-8786-289d601f703f`.

---
## 2026-11-30T11:50:47Z
Sender: `c7ac0ea3-7af9-4c71-8786-289d601f703f`

Execute Milestone M1 asset, chart, and technical ledger preparation:
1. Install `python-pptx`, `openpyxl`, and `reportlab` into Python 3.10 (`pip install python-pptx openpyxl reportlab`) and verify imports (`pptx`, `openpyxl`, `reportlab`, `docx`, `pymupdf`, `PIL`, `matplotlib`).
2. Populate `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets\`:
   - `logos/`, `logos/partners/`, `bb1/`, `pcb/`, `field/`, `desktop/`, `bb2/`, `charts/`.
3. Compute English 6-bit Hamming-distance pairs directly from `c:\Projects\braile_bridge\braile\braile.ino` and write reconciled specs into `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_specs.json`.
