# TEST_READY.md — BrailleBridge APICTA E2E Verification Suite

**Status**: READY FOR M5 VERIFICATION GATE (v2 Updated Rules)  
**Architecture Doc**: `c:\Projects\braile_bridge\TEST_INFRA.md`  
**Suite Directory**: `c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\`  
**Self-Test Suite**: `c:\Projects\braile_bridge\.agents\teamwork\test_writer_e2e_v2\test_e2e_suite_v2.py`

---

## 1. Delivered Verification Modules

| File | Scope Verified |
|---|---|
| `APICTA_Championship_Package\_e2e_tests\common.py` | Canonical 22 APAC economy aliases, 10 expected deliverable paths, brand hex tokens (`#001242`, `#FF7315`, `#FAF6F0`/`#FFFDF9`/`#FFFFFF`), transparent PNG alpha-ratio validator (`check_transparent_png`), excluded IRL/motor SHA256 hash collector (`collect_excluded_image_hashes`), BrailleBridge logo tokens, decimal/abbreviation-safe sentence splitter, word counter |
| `APICTA_Championship_Package\_e2e_tests\verify_deck.py` | 15 main + `>=6` appendix slides parity across `.pptx`/`.pdf`/`.html` (plain hand-editable text-box compatible); speaker notes on Slides 1–15; `<=35` body words & zero `>2`-sentence paragraphs on Slides 1–15; official BrailleBridge logo + brand palette; BERDO/DU/Sightsavers logo isolation to Slide 10 (+ optional appendix); **mandatory RGBA transparent PNG check** (`alpha < 250` > `0.5%`) on every embedded image; **mandatory strict exclusion** of IRL BERDO/DU photos & BB2 motor/servo photos (`crop_*`, `proto_*`, `MY PICS`, `du-photo-*`, `_build/assets/field/*`); Slide 13 Folder 2 BB2 render + honest `Mini V0 / Early R&D` framing (without `crop_motor`/`crop_servo`); `200 DPI` PNG export via `pymupdf` |
| `APICTA_Championship_Package\_e2e_tests\verify_script.py` | `1,050–1,250` spoken words; cumulative timestamps ending `8:30–9:30`; `<=25s` story hook & zero intro fluff; `BrailleBridge 2` & `BrailleBridge 3` + `BrailleBridge_v12.exe` + Student tab cues; `Plan A/B/C` fallbacks; 2-sentence close |
| `APICTA_Championship_Package\_e2e_tests\verify_xlsx.py` | 22 distinct Asia-Pacific country rows; zero blank cells; cited external source per row; Braille script & `JP1`/`J5` power columns; `>=5` live Excel `=` formulas (`data_only=False`) & zero formula errors (`data_only=True`); `.docx` & `.pdf` counterparts |
| `APICTA_Championship_Package\_e2e_tests\verify_qa.py` | 20 numbered questions (`Q1–Q20`); 1-sentence punchy answer; `<=4`-sentence expanded answer; valid Appendix Slide ID (`A1–A7` / `Slide 16–22`); judge composure notes; mandatory APICTA topic coverage |
| `APICTA_Championship_Package\_e2e_tests\verify_package_and_citations.py` | Dual-location non-zero existence & byte-size parity (`APICTA_Championship_Package\` and `Downloads\APICTA_Championship_Package\`); Downloads cleanliness (no `_e2e_tests/` or `_build/`); stale error scan (`180 ms`, `~52 WPM`, `$44,850`, `J4.19`, `SHIFT=23`, `70% of revenue`, `TBD`/`TODO`, unverified BB2 claims) |
| `APICTA_Championship_Package\_e2e_tests\run_all_e2e.py` | Master orchestrator running all 5 verifiers, emitting clean JSON (`--json` / `--json-out`) + human summary, exit `0` only on full pass |

---

## 2. Verification Self-Test Evidence

1. **Syntax & CLI `--help`**: All 7 `.py` modules compiled cleanly via `python -m py_compile` (exit `0`) and CLI `--help` verified.
2. **Synthetic Pass + Adversarial Failure Suite (`pytest`)**:
   - Command: `python -m pytest c:\Projects\braile_bridge\.agents\teamwork\test_writer_e2e_v2\test_e2e_suite_v2.py -v`
   - Result: **6 passed in 118.39s** covering:
     - `check_transparent_png` (passes genuine RGBA >0.5% transparency; rejects RGB PNG, opaque RGBA PNG, JPEG, and <=0.5% transparency) and `collect_excluded_image_hashes` against real IRL/motor files.
     - Plain hand-editable 22-slide decks on `#FFFFFF` and `#FAF6F0` with zero decorative `AUTO_SHAPE`s, official transparent BrailleBridge logo, isolated Slide 10 partner logos, and transparent Folder 2 BB2 render on Slide 13.
     - Adversarial rejections: opaque RGB/RGBA/JPEG in `.pptx` and `.html`, IRL BERDO/DU photos in `.pptx` and `.html`, BB2 motor/servo photos (`crop_motor`, `proto_servo_tilted_clean`) in `.pptx` and `.html`, missing Folder 2 render or missing `Mini V0 / Early R&D` framing on Slide 13, missing BrailleBridge logo, partner logo leak on Slide 4, >35 body words on Slide 3, >2-sentence paragraph on Slide 5, missing speaker notes on Slide 12, and full `run_all_e2e` pipeline + stale `180 ms` citation rejection.

---

## 3. Final M5 Gate Command

```powershell
python c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\run_all_e2e.py `
  --pkg-dir c:\Projects\braile_bridge\APICTA_Championship_Package `
  --downloads-dir "C:\Users\Samin Yeasar\Downloads\APICTA_Championship_Package" `
  --png-dir c:\Projects\braile_bridge\APICTA_Championship_Package\_build\e2e_slide_pngs `
  --json-out c:\Projects\braile_bridge\APICTA_Championship_Package\_build\e2e_report.json
```

