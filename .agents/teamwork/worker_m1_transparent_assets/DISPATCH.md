# Task Assignment — Worker M1b: Transparent RGBA Assets (`worker_m1_transparent_assets`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\worker_m1_transparent_assets`
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md`
- **Project Plan**: `c:\Projects\braile_bridge\PROJECT.md`
- **Prior Asset Ledger**: `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_specs.json`

## Objective
Create `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets_transparent\` containing **100% genuine transparent-background RGBA PNGs** for the plain, hand-editable presentation deck, strictly obeying the user's latest directive:

1. **Strict Exclusions (DO NOT COPY OR INCLUDE ANY OF THESE)**:
   - **NO IRL BERDO or DU photos** (`website\newsection\BERDO\MY PICS\*`, `website\newsection\DU\du-photo-*`, `_build\assets\field\*`).
   - **NO BB2 motor/servo prototype photos** (`crop_motor.jpg`, `crop_servo_tilted.jpg`, `crop_servos.jpg`, `_build\assets\bb2\proto_*`).
2. **Every Single Image in `assets_transparent/` MUST be an RGBA PNG with Verified Transparent Background (`alpha == 0` pixels > 1%)**:
   - **`logos/`**: Official BrailleBridge logos (`logo-braille.png`, `logo-braille-on-orange.png`, `logo-wordmark.png`, `logo-mark.png`) — verify RGBA + non-zero `alpha == 0` pixel count.
   - **`logos/partners/`** (for Slide 10 Field Validation ONLY): `berdo-new-logo-Z-1.png`, `du-logo.png` (from `du-logo.webp`), `sightsavers-logo.png`, `একুশে_পদক.png` — inspect every one via Pillow & `view_file`; if any has a solid white background, strip the outer white background cleanly to `alpha=0`!
   - **`bb1/`**: `hero-device.png`, `device-top-refined.png`, `shot-01-front-switches.png`, `shot-02-angle-wedge.png`, `shot-04-iso-switches.png`, `shot-06-hinge-back.png`, `shot-08-top-switches.png`, `shot-09-bottom-bay.png`, `shot-10-side-profile.png` — verify RGBA + transparent background!
   - **`pcb/`**: `view_iso_3d.png`, `view_top_3d.png`, `view_bottom_3d.png`, `view_esp32_3d.png`, `view_top_2d.png` (for `view_top_2d.png`, cleanly make outer solid dark/white margin transparent or add clean rounded-corner alpha mask so it passes RGBA transparency!).
   - **`desktop/`**: `light_student.png`, `light_teacher.png`, `light_exports.png`, `light_learn.png` — convert to RGBA PNG with a clean rounded-corner transparent outer margin/frame (keeping 100% of the crisp Word-style UI intact inside!) so they have genuine `alpha == 0` transparent borders and look clean on any slide background!
   - **`bb2/`** (**ONLY Folder 2 visuals from `Indonesia Version Docs\2\`**):
     - `bb2_tablet_hero.png`, `bb2_tablet_cutaway.png`, `bb2_macro_dots.png`, `bb2_pin_cross_section.png`, `bb2_scale_comparison.png`, `bb2_chart_cost_per_cell.png`, `bb2_chart_actuators_doc.png`, `bb2_chart_write_time.png` (from `BrailleBridge2_Research_Case_Study.docx`)
     - `bb2_miniv0_exploded.png`, `bb2_miniv0_bridge_top.png`, `bb2_miniv0_carriage_levers.png`, `bb2_miniv0_cutaway_iso.png`, `bb2_miniv0_cutaway_front.png` (from Sketches PDF)
     - Cleanly remove the solid studio background (white/grey/dark canvas connected to edges via flood-fill / smooth anti-aliased edge alpha) so every 3D render and diagram floats cleanly with `alpha == 0` background! Visually inspect key results via `view_file` to ensure the 3D device/pins/text are NOT eaten away!
   - **`charts/`**: Regenerate all 4 charts (`chart_cost_comparison.png`, `chart_class30_cost.png`, `chart_buy_to_give_3yr.png`, `chart_bb2_actuators.png`) at 300 DPI with **`transparent=True`** in `plt.savefig(...)`, fixing the log-axis TeX label rendering bug in `chart_bb2_actuators.png` (`text.parse_math=False` and plain `1`, `10`, `100`, `1,000`, `6,000` tick labels!). Visually inspect all 4 charts via `view_file`!
3. Also delete the old v1 draft files inside `c:\Projects\braile_bridge\APICTA_Championship_Package\01_Presentation_Deck\` and `_build\m3_preview_pngs\` so `worker_m3_deck_v2` starts from a clean slate!
4. Run a Python verification script over every PNG in `assets_transparent/` confirming: format == `PNG`, mode == `RGBA`, `alpha == 0` ratio >= 2%, zero excluded IRL/motor photos.

Write `progress.md` (`Last visited:` UTC) and `handoff.md` in `c:\Projects\braile_bridge\.agents\teamwork\worker_m1_transparent_assets\`, then notify `c7ac0ea3-7af9-4c71-8786-289d601f703f`.
