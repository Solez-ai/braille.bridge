# Handoff Report — Worker M1 (`worker_m1_assets`)

**Status**: Complete (Hard Handoff)  
**Timestamp**: `2026-11-30T11:58:30Z`  
**Deliverables Root**: `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\`

---

## 1. Observation
1. **Python 3.10.0 Toolchain Installation & Imports**:
   - Executed `pip install python-pptx openpyxl reportlab` in `c:\Projects\braile_bridge` (Python 3.10.0).
   - Verified versions via `python -c "import pptx, openpyxl, reportlab, docx, pymupdf, PIL, matplotlib; ..."`:
     `ALL_IMPORTS_OK 1.0.2 3.1.5 5.1.0 1.2.0 1.28.2 12.2.0 3.10.5`.
2. **Source Repositories Directly Inspected**:
   - `c:\Projects\braile_bridge\braile\braile.ino`: `brailleDict[]` contains 54 entries (`26` English letters `a–z`, `52` non-null Bharati Bangla entries), `DEFAULT_DEBOUNCE_MS = 15`, `DEFAULT_WINDOW_MS = 0`, `CHORD_HOLD_MAX_MS = 5000`, GPIO `DOT_1=14, DOT_2=12, DOT_3=13, DOT_4=27, DOT_5=26, DOT_6=25, SPACE=33, SHIFT=32`.
   - `c:\Projects\braile_bridge\hardware\bb1_wiring_board_v4\exports\bb1_wiring_board_v4_pins.csv` & `FINAL_REPORT_v4.md`: `71` footprint pins (`41` connected, `30` NC), `15` active nets, `12` GND pins, `31` vias (`27` GND stitching + `4` signal), `66.0 × 52.0 × 1.2 mm`, `0` ERC errors/warnings, `0` DRC violations, `0` netlist parity mismatches; `J2.19 = VIN`, `J5 = [1:VIN(MOD_IN), 2:GND, 3:VOUT(V5_MOD), 4:EN(NC)]`, `JP1 = [1:SW_BACK, 2:DIODE_IN, 3:V5_MOD]`.
   - `c:\Projects\braile_bridge\braille-desktop\relay.py` (lines 475–478): preset MAC profiles `BrailleBridge 2` (`70:4B:CA:04:33:C2`) and `BrailleBridge 3` (`E8:6B:EA:4C:71:03`).
   - `C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_motor.jpg` (`396×457`), `crop_servos.jpg` (`396×457`), `crop_servo_tilted.jpg` (`324×914`) inspected via `view_file` and pixel-row/column jump detection:
     - `crop_motor.jpg` had left margin `x < 20`, top collage sliver `y < 156`, bottom margin `y >= 437`.
     - `crop_servos.jpg` had left margin `x < 20`, top white strip `y < 44`.
     - `crop_servo_tilted.jpg` had left-edge sliver `x < 79`, right margin `x >= 304`, top/bottom margins `y < 44` / `y >= 894`, and horizontal seam at `y = 326`.
3. **Asset Bank Populated (`58` verified image files across `8` directories)**:
   - `logos/` (`6` PNGs): `logo-braille.png`, `logo-braille-on-orange.png`, `logo-wordmark.png`, `logo-wordmark-on-orange.png`, `logo-mark.png`, `logo-mark-orange.png`.
   - `logos/partners/` (`5` files): `berdo-new-logo-Z-1.png`, `sightsavers-logo.png`, `du-logo.webp`, `du-logo.png` (RGBA PNG converted via Pillow), `একুশে_পদক.png`.
   - `bb1/` (`9` PNGs): all 9 PNGs from `website\assets\images\`.
   - `pcb/` (`5` PNGs): all 5 PNGs from `website\assets\pcb\`.
   - `field/` (`8` files): `berdo_banner_samin.png` (true RGB PNG `1600×917` converted from `{A1BDCE99-11C5-469B-898C-038332B79CE4}.png` which carried JPEG bytes), `berdo_saidul_huq_testing.jpg`, `berdo_hands_chording.jpg`, `berdo_saidul_samin_portrait.jpg`, `du-photo-1-plaque.png`, `du-photo-2-brailler.png`, `du-photo-3-testing.jpg`, `du-photo-4-guided.jpg`.
   - `desktop/` (`4` PNGs): `light_student.png`, `light_teacher.png`, `light_exports.png`, `light_learn.png`.
   - `bb2/` (`17` PNGs):
     - `8` PNGs extracted via `zipfile` from `BrailleBridge2_Research_Case_Study.docx` (`bb2_tablet_hero.png`, `bb2_chart_cost_per_cell.png`, `bb2_chart_actuators_doc.png`, `bb2_scale_comparison.png`, `bb2_pin_cross_section.png`, `bb2_tablet_cutaway.png`, `bb2_macro_dots.png`, `bb2_chart_write_time.png`).
     - `5` PNGs (`1500×900`) extracted via `pymupdf` from Folder 2 Sketches PDF (`xref=273` -> `bb2_miniv0_exploded.png`, `314` -> `bb2_miniv0_bridge_top.png`, `353` -> `bb2_miniv0_carriage_levers.png`, `365` -> `bb2_miniv0_cutaway_iso.png`, `369` -> `bb2_miniv0_cutaway_front.png`).
     - `4` cleanly cropped prototype PNGs (`proto_motor_clean.png` `376×281`, `proto_servos_clean.png` `376×413`, `proto_servo_tilted_clean.png` `225×281`, `proto_servo_upright_clean.png` `225×565`) inspected via `view_file` — zero borders or collage seams.
   - `charts/` (`4` PNGs at 300 DPI): `chart_cost_comparison.png`, `chart_class30_cost.png`, `chart_buy_to_give_3yr.png`, `chart_bb2_actuators.png` — all 4 inspected via `view_file` after fixing Matplotlib mathtext `$` parsing (`text.parse_math=False`) and converting `chart_buy_to_give_3yr.png` to a 2-panel side-by-side chart with offset Year 2 badge (`(-28, 12)`).
4. **Canonical Specs & Hamming Computation (`canonical_specs.json`)**:
   - Computed directly from `braile/braile.ino` `brailleDict[]`: `51` Hamming-distance-1 English pairs across 26 letters; maximum degree `5` neighbors for `['f', 'g', 'k', 'l', 'm', 'n', 'o', 'p', 'q']`; minimum degree `1` neighbor for `['w']` (`j`).
   - Reconciled `30 × Perkins SMART ($1,895)` = `$56,850` (noting the `$44,850` typo in `Comparison.docx` line 131), decode-on-release `15 ms` / `100+ WPM` timing, `Business_Model.docx` 3-year `$28.50` realized pricing (`500/2,000/5,000` sold → `236/945/2,362` free, `$70,875` Impact Fund), `Apache 2.0` license, BERDO/DU field evidence, and honest BB2 Mini V0 R&D stage.

---

## 2. Logic Chain
1. Installing `python-pptx`, `openpyxl`, and `reportlab` into Python 3.10.0 unblocks all M2/M3/M4 `.pptx`, `.xlsx`, and `.pdf` builders alongside pre-installed `python-docx`, `pymupdf`, `Pillow`, and `matplotlib`.
2. Re-saving `{A1BDCE99-11C5-469B-898C-038332B79CE4}.png` as `berdo_banner_samin.png`, converting `du-logo.webp` to `du-logo.png`, and converting Folder 2 PDF JPEGs (`xref=273, 314, 353, 365, 369`) to PNG guarantees `python-pptx` and headless HTML/PDF consumers never choke on WEBP or mismatched JPEG-in-PNG headers.
3. Surgical pixel-seam cropping of `crop_motor.jpg`, `crop_servos.jpg`, and `crop_servo_tilted.jpg` (confirmed via `view_file`) removes distracting collage edges so BB2 physical prototype photos look editorial on Slide 13 and Appendix A6.
4. Visual inspection of the initial Matplotlib charts caught two defects (`$4,000–$6,000` rendered as LaTeX math and Year 2 `$23,625` badge overlapping `2,000` / upward line); disabling `text.parse_math` and splitting `chart_buy_to_give_3yr.png` into two synchronized panels eliminated both defects completely (confirmed via second `view_file` pass).
5. Parsing `braile.ino`, `bb1_wiring_board_v4_pins.csv`, and `relay.py` programmatically into `_build/canonical_specs.json` ensures M2/M3/M4/E2E reference exact, verified hardware and firmware numbers with zero drift.

---

## 3. Caveats
- Note that `canonical_specs.json` covers all internal engineering, BOM, PCB, Hamming, multi-ESP32, competitor pricing, Buy-to-Give, BERDO/DU field, and BB2 R&D specifications; the 22-country external epidemiological dataset (`WHO`/`IAPB`/`UNESCO`) is handled separately by `spec_miner_m1_apac` (producing `canonical_data.json` / APAC country records for M2).
- `bb2/proto_servo_tilted_clean.png` (`225×281`) holds the upper angled servo view from `crop_servo_tilted.jpg`, and `bb2/proto_servo_upright_clean.png` (`225×565`) holds the lower upright seated servo view, giving M3 both clean crops without any collage seam.
- Build helper scripts (`prepare_assets.py`, `generate_charts.py`, `build_canonical_specs.py`) reside cleanly inside `APICTA_Championship_Package\_build\scripts\` so final M5 packaging can keep them out of the clean user-facing deliverable folders and `Downloads`.

---

## 4. Conclusion
Milestone M1 asset, chart, Python toolchain, and technical ledger preparation is **100% complete and verified**:
- Python 3.10.0 has all 7 required libraries verified (`pptx`, `openpyxl`, `reportlab`, `docx`, `pymupdf`, `PIL`, `matplotlib`).
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets\` holds **58 format-verified images** across `logos/` (6), `logos/partners/` (5), `bb1/` (9), `pcb/` (5), `field/` (8), `desktop/` (4), `bb2/` (17), and `charts/` (4).
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_specs.json` contains all reconciled technical, financial, field, BB2 R&D, and Hamming-distance specs parsed directly from source code and KiCad CSVs.

---

## 5. Verification Method
Run the following commands from `c:\Projects\braile_bridge`:
1. Verify all Python imports:
   `python -c "import pptx, openpyxl, reportlab, docx, pymupdf, PIL, matplotlib; print('OK')"`
2. Verify all 58 staged images (format matches extension, non-zero dimensions, Pillow `.verify()` passes):
   `python APICTA_Championship_Package\_build\scripts\prepare_assets.py`
3. Recompute Hamming pairs and `canonical_specs.json` from `braile/braile.ino` and `bb1_wiring_board_v4_pins.csv`:
   `python APICTA_Championship_Package\_build\scripts\build_canonical_specs.py`
4. Inspect cropped BB2 photos (`_build\assets\bb2\proto_*.png`) and all 4 charts (`_build\assets\charts\*.png`) visually; any clipped text, overlapping labels, collage seams, or mismatched image formats invalidates this verification.
