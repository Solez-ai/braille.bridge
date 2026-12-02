# BRIEFING — 2026-11-30T13:25:00Z

## Mission
Build the plain, clean, hand-editable 22-slide BrailleBridge APICTA Deck (15 main + 7 hidden Q&A appendix) in `.pptx`, `.html`, and `.pdf` inside `APICTA_Championship_Package\01_Presentation_Deck\` using exclusively transparent RGBA PNGs from `_build/assets_transparent/` and passing `verify_deck.py` + visual inspection.

## 🔒 My Identity
- Archetype: worker_m3_deck_v2
- Roles: implementer, qa, specialist
- Working directory: c:\Projects\braile_bridge\.agents\teamwork\worker_m3_deck_v2
- Original parent: c7ac0ea3-7af9-4c71-8786-289d601f703f
- Milestone: M3 (15-Slide Plain Deck + 7 Appendix Slides)

## 🔒 Key Constraints
- Plain, clean, hand-editable PowerPoint layout: NO decorative background boxes, rounded card rectangles, heavy borders, or pill badges. Clean `#FAF6F0`/`#FFFFFF` backgrounds (and optional clean `#001242` on Slide 1 & Slide 15), official BrailleBridge logo, clean native text boxes, crisp `#001242` headings & `#FF7315` accents, clean native tables, floating transparent PNGs.
- 100% Transparent RGBA PNGs ONLY: Source ALL images exclusively from `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets_transparent\`.
- ZERO IRL BERDO/DU photos and ZERO BB2 motor/servo photos (`crop_motor`, `crop_servo`, `proto_*`).
- Partner logos (`berdo-new-logo-Z-1.png`, `du-logo.png`, `sightsavers-logo.png`, `একুশে_পদক.png`) ONLY on Slide 10 (Field Validation) and optional Appendix A7.
- 3-Second Readability on Slides 1–15: `<= 35` body words per main slide and `0` paragraphs `> 2` sentences.
- Speaker notes populated on all 15 main slides + Appendix jump cues on A1–A7 (hidden `show="0"`).
- Authoritative truths: `DEFAULT_WINDOW_MS = 0` (`15 ms` debounce, `100+ WPM` peak / `40–70 WPM` sustained), PCB v4 `D1=14, D2=12, D3=13, D4=27, D5=26, D6=25, SPACE=33, SHIFT=32, J2.19=VIN`, `30 × $1,895 = $56,850`, `70% of surplus = $10.50` Impact Fund, BB2 Mini V0 honest `Early-Stage R&D / Mini V0` (not blind-reader tested, `1×` 40×25 is 3D concept only).

## Current Parent
- Conversation ID: c7ac0ea3-7af9-4c71-8786-289d601f703f
- Updated: 2026-11-30T13:25:00Z

## Task Summary
- **What to build**: `BrailleBridge_APICTA_Deck.pptx`, `BrailleBridge_APICTA_Deck.html`, `BrailleBridge_APICTA_Deck.pdf` (15 main + 7 hidden appendix = 22 slides, 16:9 `13.333 × 7.5 in`).
- **Success criteria**: Pass `verify_deck.py` + `verify_package_and_citations.py` (text scan) + visual PNG inspection via `view_file`.
- **Interface contracts**: `PROJECT.md`, `TEST_INFRA.md`, `canonical_specs.json`, `research_22_countries.json`.
- **Code layout**: `APICTA_Championship_Package\01_Presentation_Deck\` (deliverables) + `APICTA_Championship_Package\_build\scripts\build_deck.py` (build script).

## Key Decisions Made
- Starting inspection of existing `_build/scripts/build_deck.py` and `assets_transparent/` before authoring clean v2 deck generator.

## Artifact Index
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_specs.json` — Hardware, firmware, PCB, financial, BB2, field validation specs
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json` — External citations & 22 APAC countries
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\assets_transparent\` — 43 verified RGBA transparent PNGs

## Change Tracker
- **Files modified**: None yet
- **Build status**: Not yet built
- **Pending issues**: Build v2 plain hand-editable deck, export PDF/HTML, verify with `verify_deck.py` & visual inspection.

## Quality Status
- **Build/test result**: Pending
- **Lint status**: N/A
- **Tests added/modified**: N/A
