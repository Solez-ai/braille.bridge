# BRIEFING — 2026-11-30T12:15:00Z

## Mission
Build the 22-slide APICTA presentation deck (`01_Presentation_Deck/BrailleBridge_APICTA_Deck.{pptx,html,pdf}`) passing all E2E checks and visual PNG audit.

## 🔒 My Identity
- Archetype: Worker M3
- Roles: implementer, qa, specialist
- Working directory: c:\Projects\braile_bridge\.agents\teamwork\worker_m3_deck
- Original parent: c7ac0ea3-7af9-4c71-8786-289d601f703f
- Milestone: M3

## 🔒 Key Constraints
- Exact 15 main slides (`Slides 1–15`) + 7 hidden Q&A Appendix slides (`Slides 16–22`, `show="0"` in `.pptx`, `data-role="appendix"` in `.html`).
- Brand palette `#001242`, `#FAF6F0`/`#FFFDF9`, `#FF7315` + official BrailleBridge logos (`_build/assets/logos/`) consistently.
- BERDO, Dhaka University, and Sightsavers logos ONLY on Slide 10 and optional Appendix A7 — NEVER on Slides 1–9 or 11–15.
- Slide 13 (BB2 R&D) MUST embed BOTH Folder 2 renders (`bb2_tablet_hero.png` / `bb2_miniv0_*.png`) AND cleanly cropped physical prototype photos (`proto_servos_clean.png` / `proto_motor_clean.png`), honestly labeled `Early-Stage R&D / Mini V0 Prototype + 3D Concept`.
- 3-Second Readability on Slides 1–15: `<= 35` body words per main slide and `0` paragraphs `> 2` sentences.
- Zero stale specs (`180 ms` as current, `~52 WPM` cap, `$44,850` typo, `J4.19` stale pinout, `70% of revenue`).
- Speaker notes populated on all 15 main slides + jump cues on A1–A7.
- Standalone offline HTML deck with base64-embedded assets, keyboard `←/→/Space/F/N` nav, speaker notes drawer, slide jump `1–15` + `A1–A7`, timer badge, zero external network calls.
- Pixel-accurate 16:9 PDF exported via Chrome headless `@page { size: 13.333in 7.5in; margin: 0; }`.

## Current Parent
- Conversation ID: c7ac0ea3-7af9-4c71-8786-289d601f703f
- Updated: 2026-11-30T12:15:00Z

## Task Summary
- **What to build**: `BrailleBridge_APICTA_Deck.pptx`, `BrailleBridge_APICTA_Deck.html`, `BrailleBridge_APICTA_Deck.pdf` inside `c:\Projects\braile_bridge\APICTA_Championship_Package\01_Presentation_Deck\`.
- **Success criteria**: `verify_deck.py` passes with 0 errors + 22 rendered PNGs visually inspected via `view_file` for zero clipping/overlap/editorial quality.
- **Interface contracts**: `PROJECT.md` Slide ID Contract (`1–15` main, `16–22` = `A1–A7`), `TEST_INFRA.md` AC-1.1..AC-1.7, `canonical_specs.json`, `research_22_countries.json`.
- **Code layout**: Deliverables in `APICTA_Championship_Package\01_Presentation_Deck\`; build script in `APICTA_Championship_Package\_build\scripts\`.

## Key Decisions Made
- Inspect `_build/assets/` image dimensions and charts before designing exact coordinates for both HTML/CSS (used to print PDF via headless Chrome) and PPTX (`python-pptx`) so all 3 formats have editorial polish and slide parity.

## Artifact Index
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\canonical_specs.json` — Verified engineering/financial/BB2 specs
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_build\research_22_countries.json` — Verified WHO/GBD/IAPB/TBS/NFB citations and 22 APAC countries
- `c:\Projects\braile_bridge\APICTA_Championship_Package\_e2e_tests\verify_deck.py` — E2E deck verifier

## Change Tracker
- **Files modified**: None yet
- **Build status**: Not started
- **Pending issues**: Need to check asset dimensions and Chrome/Edge availability, then author HTML/PDF + PPTX generator.
