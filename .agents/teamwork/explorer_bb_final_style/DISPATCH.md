# Task Assignment — Explorer: `BB FINAL PPT.pptx` Design DNA (`explorer_bb_final_style`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\explorer_bb_final_style`
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md`
- **Target Reference Deck**: `c:\Projects\braile_bridge\Indonesia Version Docs\BB FINAL PPT.pptx`

## Objective
Perform a complete visual + programmatic design autopsy of `c:\Projects\braile_bridge\Indonesia Version Docs\BB FINAL PPT.pptx` and save reference PNGs + a structured design specification so our fresh Deck Worker (`worker_m3_deck_v2`) can clone/extend its exact championship aesthetic:
1. **Export All 8 Slides of `BB FINAL PPT.pptx` to High-Res PNGs**:
   - Save into `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\ref_bb_final_pngs\slide_01.png` .. `slide_08.png`.
   - Try PowerPoint COM `Slide.Export` / `ExportAsFixedFormat` (with clean subprocess timeout & cleanup if COM hangs in headless mode — wait: check if `POWERPNT.EXE` COM works when run interactively/briefly or via `Presentation.Export`, OR inspect embedded slides/theme/XML + check if any PDF export of `BB FINAL PPT.pptx` already exists in `Indonesia Version Docs\`!). Wait—check `Indonesia Version Docs\` first (`list_dir`) to see if a `.pdf` of `BB FINAL PPT` already exists! If PowerPoint COM works with a 15–20s timeout, export all 8 slides cleanly; if COM times out, document clearly and extract/render every asset, background, font, and geometry from `BB FINAL PPT.pptx` via `python-pptx` + inspect `BB FINAL PPT` XML + build an accurate Chrome/HTML preview render of the slides or report cleanly. (Wait: test COM with a 20s timeout first—sometimes Office COM only needs >8s on cold start!)
2. **Visual Inspection of Every Slide (`view_file`)**:
   - View every exported PNG (`slide_01.png` .. `slide_08.png`) via `view_file` and describe the exact visual composition, whitespace ratio, header/eyebrow placement, card/border restraint, typography contrast, image framing, shadows/corners, color usage, and footer/logo placement on each of the 8 slides!
3. **Programmatic `python-pptx` & OpenXML Design DNA Extraction**:
   - Slide dimensions (`width`, `height`), slide masters/layouts count & names (note whether `BB FINAL PPT.pptx` can be opened directly as a base template in `python-pptx` and its slide layouts/theme cloned or inherited!).
   - Exact RGB/theme palette colors across backgrounds, titles, eyebrows, body text, cards, tables, lines/accents, badges.
   - Exact font families, font sizes (`pt`), bold/italic/caps/letter-spacing, line spacing, paragraph spacing, margins (`left/top/right/bottom`).
   - Exact shape coordinates & styling patterns (corner radii, border widths/colors, drop shadows, fills, transparency, image aspect ratios/cropping).
   - Check what `worker_m3_deck` already produced in `c:\Projects\braile_bridge\APICTA_Championship_Package\01_Presentation_Deck\` (if anything) and diagnose specifically why it looked "too ugly" compared to `BB FINAL PPT.pptx`, listing concrete fixes!

Write `progress.md` (`Last visited:` UTC), `analysis.md` (with `design_dna.json` saved at `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\bb_final_design_dna.json`), and `handoff.md` in `c:\Projects\braile_bridge\.agents\teamwork\explorer_bb_final_style\`, then notify orchestrator `c7ac0ea3-7af9-4c71-8786-289d601f703f` via `send_message`.
