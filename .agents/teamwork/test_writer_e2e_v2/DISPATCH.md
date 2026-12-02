# Task Assignment — E2E Test Suite Update (`test_writer_e2e_v2`)

- **Working Directory**: `c:\Projects\braile_bridge\.agents\teamwork\test_writer_e2e_v2`
- **Authoritative Request (READ IN FULL FIRST)**: `c:\Projects\braile_bridge\.agents\teamwork\ORIGINAL_REQUEST.md`
- **Project Scope & Current Test Docs**:
  - `c:\Projects\braile_bridge\PROJECT.md`
  - `c:\Projects\braile_bridge\TEST_INFRA.md`
  - `c:\Projects\braile_bridge\TEST_READY.md`
  - `c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\`

## Objective
Update `c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\` (`common.py`, `verify_deck.py`, and `verify_package_and_citations.py` if needed), `c:\Projects\braile_bridge\.agents\teamwork\test_writer_e2e\test_e2e_suite.py` (or a v2 test suite inside your working dir), `c:\Projects\braile_bridge\TEST_INFRA.md`, and `c:\Projects\braile_bridge\TEST_READY.md` to match the user's latest `2026-11-30T13:00:01Z` directive in `ORIGINAL_REQUEST.md`:
1. **Every Embedded Deck Image Must Be Transparent RGBA PNG**:
   - In `verify_deck.py`, inspect EVERY embedded image in `.pptx` (via `shape.image.blob` + Pillow) and every embedded `<img>` in `.html` (decoding base64 or local file + Pillow): assert `img.mode in ("RGBA", "LA", "PA")` (specifically `RGBA` PNG) AND that transparent pixels (`alpha < 250` or `alpha == 0`) are present (`> 0.5%` of pixels), failing if any opaque RGB/JPEG image is embedded in the deck!
2. **Strict Image Exclusion Enforcement (ZERO IRL BERDO/DU Photos, ZERO BB2 Motor/Servo Photos)**:
   - Compute SHA256 hashes of all source IRL photos (`website\newsection\BERDO\MY PICS\*`, `website\newsection\DU\du-photo-*`) AND all BB2 motor/servo photos (`C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_*.jpg`, `_build\assets\bb2\proto_*`, `_build\assets\field\*`), plus filename/alt-text substring patterns (`crop_motor`, `crop_servo`, `proto_motor`, `proto_servo`, `du-photo`, `berdo_saidul`, `berdo_hands`, `berdo_banner`, `MY PICS`).
   - Fail `verify_deck.py` immediately if ANY excluded IRL photo or motor/servo photo appears on ANY slide of `.pptx` or `.html`!
3. **Update Slide 13 (BB2 R&D) Check**:
   - Verify Slide 13 embeds clean transparent Folder 2 BB2 visual render(s) (`Indonesia Version Docs\2\`) + honest `Mini V0 / Early R&D` stage text, WITHOUT requiring `crop_motor`/`crop_servo`!
4. **Update Plain Hand-Editable Deck Structure Check**:
   - Keep: 15 main slides + `>=6` Appendix slides across `.pptx`, `.pdf`, `.html`; speaker notes on all 15 main slides; `<=35` body words and `0` paragraphs `>2` sentences on Slides 1–15; official BrailleBridge logo + brand colors `#001242` / `#FF7315` / `#FAF6F0` (or `#FFFFFF`); BERDO/DU/Sightsavers partner logos strictly isolated to Slide 10 (and optional Appendix A7); 200 DPI PNG export.
   - Ensure `verify_deck.py` does NOT penalize plain text-box layouts (no decorative boxes/cards required!) and optionally reports shape/card count cleanliness.
5. Re-run `python -m py_compile` and synthetic `pytest` unit tests (including adversarial tests for opaque non-transparent image failure, excluded IRL BERDO/DU photo failure, and excluded `crop_motor`/`crop_servo` failure!), and update `TEST_INFRA.md` and `TEST_READY.md`.

Write `progress.md` (`Last visited:` UTC) and `handoff.md` in `c:\Projects\braile_bridge\.agents\teamwork\test_writer_e2e_v2\`, then notify `c7ac0ea3-7af9-4c71-8786-289d601f703f`.

## 2026-11-30T13:01:23Z

Sender: `c7ac0ea3-7af9-4c71-8786-289d601f703f`

Update the E2E verification suite (`_e2e_tests\common.py`, `verify_deck.py`, `verify_package_and_citations.py` if needed), `TEST_INFRA.md`, `TEST_READY.md`, and `pytest` tests (`c:\Projects\braile_bridge\.agents\teamwork\test_writer_e2e_v2\test_e2e_suite_v2.py`) so that:
1. Mandatory Transparent Image Check: Every embedded image across `.pptx` and `.html` MUST be a PNG in `RGBA` (or alpha) mode with genuine transparent background pixels (`alpha < 250` > 0.5% of image area). Fail immediately on opaque RGB/JPEG embedded images!
2. Mandatory Strict Exclusion Check: Compute SHA256 hashes + filename/alt patterns for ALL IRL BERDO/DU photos (`website\newsection\BERDO\MY PICS\*`, `website\newsection\DU\du-photo-*`, `_build\assets\field\*`) AND ALL BB2 motor/servo photos (`C:\Projects\BrailleBridge2\BrailleBridge_Everything\crop_*.jpg`, `_build\assets\bb2\proto_*`). Fail immediately if ANY excluded image appears anywhere in `.pptx` or `.html`!
3. Updated Slide 13 Check: Slide 13 (BB2 R&D) requires clean transparent Folder 2 BB2 visual render(s) + honest `Mini V0 / Early R&D` framing — do NOT require `crop_motor`/`crop_servo`!
4. Plain, Clean Hand-Editable Structure: Keep 15 main + `>=6` appendix slides parity across `.pptx`/`.pdf`/`.html`, speaker notes on Slides 1–15, `<=35` body words & `0` paragraphs `>2` sentences on Slides 1–15, `#001242`/`#FF7315`/`#FAF6F0` or `#FFFFFF` brand palette, BERDO/DU/Sightsavers partner logos isolated strictly to Slide 10 (+ optional Appendix A7), and 200 DPI PNG rendering.
5. Run `python -m py_compile` and synthetic `pytest` pass + adversarial failure tests (`test_e2e_suite_v2.py`), verifying opaque image rejection, IRL photo rejection, and motor photo rejection!
