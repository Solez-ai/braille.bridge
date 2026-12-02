# Handoff Report — Worker M1b: Transparent RGBA Assets (`worker_m1_transparent_assets`)

## 1. Observation
- Read `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md` (including `2026-11-30T12:59:26Z` Follow-up), `c:\Projects\braile_bridge\PROJECT.md`, `c:\Projects\braile_bridge\.agents\teamwork\worker_m1_transparent_assets\DISPATCH.md`, and `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_specs.json`.
- Baseline audit of `APICTA_Championship_Package\_build\assets\` showed:
  - `logos/` (`logo-braille.png`, `logo-braille-on-orange.png`, `logo-wordmark.png`, `logo-mark.png`): already `RGBA` PNGs (`48.8%–73.3%` `alpha==0`).
  - `logos/partners/` (`berdo-new-logo-Z-1.png`, `du-logo.png`, `sightsavers-logo.png`, `একুশে_পদক.png`): already `RGBA` PNGs (`26.4%–77.8%` `alpha==0`, `0.0%` stray opaque white outside DU crest interior).
  - `bb1/` (9 renders: `hero-device.png`, `device-top-refined.png`, `shot-01`..`shot-10`): already `RGBA` PNGs (`2.9%–39.0%` `alpha==0`).
  - `pcb/`: 4 3D renders already `RGBA` PNGs (`43.3%–57.8%` `alpha==0`); `view_top_2d.png` (`2000x1754`) was `RGB` with `[248, 249, 251]` outer background (`0.0%` `alpha==0`).
  - `desktop/`: `light_student.png`, `light_teacher.png`, `light_exports.png`, `light_learn.png` (`1600x1000`) were `RGB` with `#FAF6F0` outer padding (`ui bbox x=[25,1574], y=[20,979]`).
  - `bb2/`: All 13 Folder 2 images had `0.0%` `alpha==0` (`bb2_tablet_hero.png`, `bb2_tablet_cutaway.png` on studio gradient `[195..235]`; `bb2_macro_dots.png` full-bleed; 5 `bb2_miniv0_*.png` on `#EEF6FF`; 5 diagrams/charts on `#FFFFFF`). Plus `proto_*.png` images existed in `_build/assets/bb2/` and `field/*` existed in `_build/assets/field/`.
  - `charts/`: All 4 charts in `_build/assets/charts/` had opaque `#FFFDF9` backgrounds (`0.0%` `alpha==0`), and `chart_bb2_actuators.png` rendered literal `$\mathdefault{10^{0}}$...` TeX strings on the log x-axis due to `text.parse_math=False` interacting with Matplotlib's default `LogFormatterMathtext`.
- Created `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\scripts\prepare_transparent_assets.py` and updated `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\scripts\generate_charts.py`.
- Executed both scripts:
  - `python APICTA_Championship_Package\_build\scripts\prepare_transparent_assets.py` -> exit code `0`
  - `python APICTA_Championship_Package\_build\scripts\generate_charts.py` -> exit code `0`
- Visually inspected all 4 regenerated charts, all 4 partner logos, `pcb/view_top_2d.png`, `desktop/light_student.png`, and all 13 `bb2/` transparent renders via `view_file`.
- Deleted 3 stale v1 files from `APICTA_Championship_Package\01_Presentation_Deck\` (`BrailleBridge_APICTA_Deck.html`, `.pdf`, `.pptx`) and 22 stale PNGs from `APICTA_Championship_Package\_build\m3_preview_pngs\`.
- Ran final programmatic audit over `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets_transparent\`:
  `FINAL AUDIT PASS: 43 RGBA PNG files, min alpha==0 = 2.94%, 0 forbidden files.`

## 2. Logic Chain
1. Because the user directive (`2026-11-30T12:59:26Z`) requires a plain, hand-editable deck where **every** embedded image is a genuine transparent-background RGBA PNG (`alpha==0 > 1%`) and strictly excludes IRL BERDO/DU photos and BB2 motor/servo photos, `_build/assets_transparent/` was built as a clean, isolated bank of 43 verified RGBA PNGs without modifying `_build/assets/` (so M2 deliverables remain undisturbed).
2. `bb2_tablet_hero.png` and `bb2_tablet_cutaway.png` had a smooth vertical studio gradient whose top/left/right 15px border fits a degree-2 2D polynomial within `1.04` RGB Euclidean distance while the thin grey guide rails in `bb2_tablet_cutaway.png` remain `dist > 20`; flood-filling `dist <= 5.5` with soft anti-aliased edge feathering (`5.5..14.0`) cleanly stripped the background (`62.9%` and `66.1%` `alpha==0`) while preserving every thin rail.
3. The 5 Mini V0 CAD renders (`#EEF6FF` background), `pcb/view_top_2d.png` (`#F8F9FB` outer margin), and the 5 white-canvas BB2 diagrams/charts (`#FFFFFF`) were cleanly keyed with anti-aliased edge handling (`15.5%–92.7%` `alpha==0`), verified both visually via `view_file` and programmatically for zero unintended interior holes (`y > 80` check).
4. Full-bleed rectangular visuals (`desktop/light_*.png` and `bb2_macro_dots.png`) received supersampled anti-aliased rounded-rectangle outer masks outside their active UI/frame bounds (`5.8%` and `5.5%` `alpha==0`) so zero UI controls or macro dots are clipped while providing clean transparent corners.
5. `generate_charts.py` was updated to set `fig.patch.set_alpha(0.0)`, `ax.patch.set_alpha(0.0)`, `transparent=True` (`81.5%–88.9%` `alpha==0`), and explicit plain ticks (`[1, 10, 100, 1000, 6000]` + `NullFormatter()` on minor ticks) on `chart_bb2_actuators.png`, eliminating the `$\mathdefault{...}$` rendering bug.
6. Clearing `01_Presentation_Deck\` and `_build\m3_preview_pngs\` ensures `worker_m3_deck_v2` cannot accidentally read or confuse stale v1 outputs.

## 3. Caveats
- Original `_build/assets/` (including `field/`, `bb2/proto_*`, and `charts/`) was preserved untouched in case any earlier script references it; `worker_m3_deck_v2` and updated `_e2e_tests/` MUST source images exclusively from `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets_transparent\`.
- In `chart_buy_to_give_3yr.png`, the small internal legend box and 3 numeric callout pills intentionally retain `#FAF6F0` fill for legibility over gridlines/bars, while `81.5%` of the chart canvas is `alpha==0`.

## 4. Conclusion
`c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets_transparent\` is complete and verified with **43 transparent-background RGBA PNGs** (`2.94%–92.7%` `alpha==0`), zero IRL BERDO/DU photos, zero BB2 motor/servo photos, fixed `chart_bb2_actuators.png` log-axis tick labels, and clean empty `01_Presentation_Deck\` and `_build\m3_preview_pngs\` directories ready for `worker_m3_deck_v2`.

### Exact File Inventory in `assets_transparent/` (43 PNGs)
- `logos/` (4): `logo-braille.png` (`73.3%`), `logo-braille-on-orange.png` (`73.3%`), `logo-wordmark.png` (`57.4%`), `logo-mark.png` (`48.8%`)
- `logos/partners/` (4, Slide 10 ONLY): `berdo-new-logo-Z-1.png` (`75.4%`), `du-logo.png` (`26.4%`), `sightsavers-logo.png` (`77.8%`), `একুশে_পদক.png` (`31.1%`)
- `bb1/` (9): `hero-device.png` (`8.8%`), `device-top-refined.png` (`3.7%`), `shot-01-front-switches.png` (`8.4%`), `shot-02-angle-wedge.png` (`39.0%`), `shot-04-iso-switches.png` (`37.5%`), `shot-06-hinge-back.png` (`11.0%`), `shot-08-top-switches.png` (`2.9%`), `shot-09-bottom-bay.png` (`4.4%`), `shot-10-side-profile.png` (`27.3%`)
- `pcb/` (5): `view_iso_3d.png` (`57.8%`), `view_top_3d.png` (`43.3%`), `view_bottom_3d.png` (`43.3%`), `view_esp32_3d.png` (`54.9%`), `view_top_2d.png` (`15.5%`)
- `desktop/` (4): `light_student.png` (`5.8%`), `light_teacher.png` (`5.8%`), `light_exports.png` (`5.8%`), `light_learn.png` (`5.8%`)
- `bb2/` (13, Folder 2 ONLY): `bb2_tablet_hero.png` (`62.9%`), `bb2_tablet_cutaway.png` (`66.1%`), `bb2_macro_dots.png` (`5.5%`), `bb2_pin_cross_section.png` (`81.6%`), `bb2_scale_comparison.png` (`91.6%`), `bb2_chart_cost_per_cell.png` (`87.2%`), `bb2_chart_actuators_doc.png` (`92.7%`), `bb2_chart_write_time.png` (`85.2%`), `bb2_miniv0_exploded.png` (`66.3%`), `bb2_miniv0_bridge_top.png` (`52.8%`), `bb2_miniv0_carriage_levers.png` (`66.6%`), `bb2_miniv0_cutaway_iso.png` (`63.1%`), `bb2_miniv0_cutaway_front.png` (`43.7%`)
- `charts/` (4): `chart_cost_comparison.png` (`88.9%`), `chart_class30_cost.png` (`87.4%`), `chart_buy_to_give_3yr.png` (`81.5%`), `chart_bb2_actuators.png` (`83.4%`)

## 5. Verification Method
Run from `c:\Projects\braile_bridge`:
```powershell
python APICTA_Championship_Package\_build\scripts\prepare_transparent_assets.py
python APICTA_Championship_Package\_build\scripts\generate_charts.py
python -X utf8 -c "
import os
from pathlib import Path
import numpy as np
from PIL import Image
root = Path(r'c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets_transparent')
forbidden = ('crop_motor', 'crop_servo', 'proto_', 'berdo_', 'du-photo', 'my pics')
files = [Path(r)/f for r,_,fs in os.walk(root) for f in fs]
assert len(files) == 43
for p in files:
    rel = str(p.relative_to(root)).lower()
    assert not any(bad in rel for bad in forbidden), rel
    with Image.open(p) as im:
        assert im.format == 'PNG' and im.mode == 'RGBA'
        a0 = (np.array(im)[:,:,3] == 0).mean() * 100
        assert a0 > 1.0, (rel, a0)
print('PASS:', len(files), 'RGBA PNGs verified')
"
```
Also confirm `APICTA_Championship_Package\01_Presentation_Deck\` and `APICTA_Championship_Package\_build\m3_preview_pngs\` contain 0 files.
Invalidation conditions: Any non-PNG file, non-RGBA image, `alpha==0 <= 1%`, presence of excluded IRL/motor images, or TeX strings on `chart_bb2_actuators.png`.
