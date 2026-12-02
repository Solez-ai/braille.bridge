"""Opaque-box E2E verifier for the APICTA Pitch Script & Multi-ESP32 Demo Choreography (.docx & .pdf)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import docx
import pymupdf as fitz

from common import DEFAULT_PKG_DIR, count_sentences, count_words, split_sentences

_TIMESTAMP_RE = re.compile(r"\b(\d{1,2}):([0-5]\d)\b")
_CUTOFF_CONTEXT_RE = re.compile(r"\b(?:cutoff|hard[- ]stop|max(?:imum)?|limit|cap|allowed)\b", re.I)
_INTRO_FLUFF_RE = re.compile(
    r"\b(?:my name is|hello everyone|hi everyone|good (?:morning|afternoon|evening)(?: judges| everyone)?|we are team|i am here today)\b",
    re.I,
)
_CUE_LINE_RE = re.compile(
    r"^(?:\[[^\]]*\]$|\([^)]*\)$|(?:STAGE|VISUAL|DEMO(?:\s+CUE)?|CUE|ACTION|TIMING|TRANSITION|SLIDE\s*\d+|PLAN\s*[ABC]|FALLBACK|CHOREOGRAPHY|TECH\s+NOTE|CAMERA|OPERATOR)\s*[:\-–—])",
    re.I,
)
_HEADING_LIKE_RE = re.compile(
    r"^(?:SECTION\s+\d+|PART\s+\d+|SLIDE\s+\d+|APPENDIX|PLAN\s+[ABC]|FALLBACK|CHOREOGRAPHY\s+TABLE|FULL\s+SPOKEN\s+SCRIPT|METADATA|SUMMARY)\b",
    re.I,
)


def _to_seconds(mm: int, ss: int) -> int:
    return mm * 60 + ss


def _strip_inline_cues(text: str) -> str:
    # Remove [bracketed stage cues], (parenthetical delivery cues), and timestamps like 0:00-0:25
    cleaned = re.sub(r"\[[^\]]*\]", " ", text)
    cleaned = re.sub(r"\([^)]*\)", " ", cleaned)
    cleaned = re.sub(r"\b\d{1,2}:[0-5]\d(?:\s*[-–—to]+\s*\d{1,2}:[0-5]\d)?\b", " ", cleaned)
    cleaned = re.sub(r"^(?:SPOKEN|SPEAK|SCRIPT|NARRATION|VOICE)\s*:\s*", "", cleaned, flags=re.I)
    return re.sub(r"\s+", " ", cleaned).strip()


def _extract_docx_streams(doc: docx.Document) -> dict[str, Any]:
    all_lines: list[str] = []
    prose_spoken_blocks: list[str] = []
    in_fallback_section = False

    for p in doc.paragraphs:
        txt = p.text.strip()
        if not txt:
            continue
        all_lines.append(txt)

        style_name = (p.style.name if p.style else "") or ""
        if style_name.lower().startswith("heading"):
            if re.search(r"\b(?:plan\s*[abc]|fallback|contingency|recovery|technical\s+checklist)\b", txt, re.I):
                in_fallback_section = True
            elif re.search(r"\b(?:script|pitch|closing|close|hook|demo)\b", txt, re.I):
                in_fallback_section = False
            continue

        if in_fallback_section:
            continue
        if _CUE_LINE_RE.match(txt) or _HEADING_LIKE_RE.match(txt):
            continue
        stripped = _strip_inline_cues(txt)
        if stripped and count_words(stripped) >= 2:
            prose_spoken_blocks.append(stripped)

    table_spoken_blocks: list[str] = []
    for tbl in doc.tables:
        if not tbl.rows:
            continue
        headers = [c.text.strip().lower() for c in tbl.rows[0].cells]
        spoken_col = None
        for idx, h in enumerate(headers):
            if any(k in h for k in ("spoken", "script", "narration", "dialogue", "voice", "lines")):
                spoken_col = idx
                break
        for r_idx, row in enumerate(tbl.rows):
            row_texts = [c.text.strip() for c in row.cells]
            all_lines.extend(t for t in row_texts if t)
            if r_idx == 0 and spoken_col is not None:
                continue
            if spoken_col is not None and spoken_col < len(row_texts):
                cell_txt = row_texts[spoken_col]
                if cell_txt and not _CUE_LINE_RE.match(cell_txt):
                    cleaned = _strip_inline_cues(cell_txt)
                    if cleaned and count_words(cleaned) >= 2:
                        table_spoken_blocks.append(cleaned)

    prose_words = sum(count_words(b) for b in prose_spoken_blocks)
    table_words = sum(count_words(b) for b in table_spoken_blocks)

    # Avoid double-counting if doc contains BOTH a spoken table and a full prose copy
    if table_words >= 700 and prose_words >= 700:
        # Prefer whichever is closer to 1050-1250 or table if structured choreography
        if 1050 <= table_words <= 1250:
            chosen_blocks = table_spoken_blocks
            source_mode = "table_spoken_column"
        else:
            chosen_blocks = prose_spoken_blocks
            source_mode = "prose_paragraphs"
    elif table_words >= prose_words:
        chosen_blocks = table_spoken_blocks
        source_mode = "table_spoken_column"
    else:
        chosen_blocks = prose_spoken_blocks
        source_mode = "prose_paragraphs"

    return {
        "all_text": "\n".join(all_lines),
        "chosen_blocks": chosen_blocks,
        "spoken_words": sum(count_words(b) for b in chosen_blocks),
        "prose_words": prose_words,
        "table_words": table_words,
        "source_mode": source_mode,
    }


def verify_script(docx_path: Path, pdf_path: Path) -> dict[str, Any]:
    errors: list[str] = []

    if not docx_path.exists() or docx_path.stat().st_size == 0:
        return {"check": "verify_script", "ok": False, "errors": [f"Missing or empty DOCX: {docx_path}"]}
    if not pdf_path.exists() or pdf_path.stat().st_size == 0:
        return {"check": "verify_script", "ok": False, "errors": [f"Missing or empty PDF: {pdf_path}"]}

    doc = docx.Document(str(docx_path))
    streams = _extract_docx_streams(doc)
    all_text = streams["all_text"]
    spoken_blocks = streams["chosen_blocks"]
    spoken_words = streams["spoken_words"]

    pdf_doc = fitz.open(str(pdf_path))
    pdf_text = "\n".join(page.get_text("text") for page in pdf_doc)
    pdf_doc.close()
    if count_words(pdf_text) < 500:
        errors.append(f"Script PDF text appears too short or unreadable ({count_words(pdf_text)} words).")

    # 1. Spoken word count (1,050 - 1,250)
    if not (1050 <= spoken_words <= 1250):
        errors.append(
            f"Spoken word count is {spoken_words} (mode={streams['source_mode']}, prose={streams['prose_words']}, table={streams['table_words']}); expected 1,050-1,250."
        )

    # 2. Timestamps: opening hook <= 0:25, cumulative end 8:30 (510s) - 9:30 (570s)
    timestamps_sec: list[tuple[str, int]] = []
    for m in _TIMESTAMP_RE.finditer(all_text):
        mm, ss = int(m.group(1)), int(m.group(2))
        if mm > 15:
            continue
        ctx_start = max(0, m.start() - 40)
        ctx_end = min(len(all_text), m.end() + 40)
        ctx = all_text[ctx_start:ctx_end]
        if mm >= 10 and _CUTOFF_CONTEXT_RE.search(ctx):
            continue
        timestamps_sec.append((m.group(0), _to_seconds(mm, ss)))

    if len(timestamps_sec) < 4:
        errors.append(f"Too few script timestamps found ({len(timestamps_sec)}); expected cumulative section timestamps.")
        max_sec = 0
        hook_end_sec = None
    else:
        max_sec = max(sec for _, sec in timestamps_sec)
        if not (510 <= max_sec <= 570):
            errors.append(
                f"Cumulative script end timestamp is {max_sec // 60}:{max_sec % 60:02d} ({max_sec}s); expected between 8:30 (510s) and 9:30 (570s)."
            )
        non_zero = [sec for _, sec in timestamps_sec if sec > 0]
        hook_end_sec = non_zero[0] if non_zero else 0
        if hook_end_sec > 25:
            errors.append(f"Opening hook ends at {hook_end_sec}s; expected <= 25s (0:25).")

    # 3. Zero intro fluff in opening spoken lines
    opening_sample = " ".join(spoken_blocks[:3])[:500]
    fluff_match = _INTRO_FLUFF_RE.search(opening_sample)
    if fluff_match:
        errors.append(f"Opening contains prohibited intro fluff: '{fluff_match.group(0)}'")

    # 4. Parallel multi-ESP32 live demo cues
    required_cues = [
        ("BrailleBridge 2", r"BrailleBridge\s*2"),
        ("BrailleBridge 3", r"BrailleBridge\s*3"),
        ("BrailleBridge_v12.exe", r"BrailleBridge_v12\.exe"),
        ("Student tab / parallel cue", r"(?:student\s+(?:document\s+)?tab|simultaneous|parallel)"),
    ]
    for label, pat in required_cues:
        if not re.search(pat, all_text, re.I):
            errors.append(f"Script missing required multi-ESP32 demo cue: {label}")

    # 5. Plan A / Plan B / Plan C fallback cues
    for plan in ("Plan A", "Plan B", "Plan C"):
        if not re.search(rf"\b{plan}\b", all_text, re.I):
            errors.append(f"Script missing required fallback cue: '{plan}'")

    # 6. 2-sentence conviction close
    closing_block = spoken_blocks[-1] if spoken_blocks else ""
    close_sentences = split_sentences(closing_block)
    if len(close_sentences) != 2:
        errors.append(
            f"Final spoken closing block has {len(close_sentences)} sentences (expected exactly 2): {close_sentences}"
        )

    return {
        "check": "verify_script",
        "ok": len(errors) == 0,
        "spoken_words": spoken_words,
        "source_mode": streams["source_mode"],
        "prose_words": streams["prose_words"],
        "table_words": streams["table_words"],
        "hook_end_sec": hook_end_sec,
        "max_timestamp_sec": max_sec,
        "closing_sentence_count": len(close_sentences),
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify APICTA Pitch Script & Demo Choreography (.docx & .pdf).")
    parser.add_argument(
        "--docx",
        type=Path,
        default=DEFAULT_PKG_DIR / "02_Pitch_Script_and_Demo" / "BrailleBridge_APICTA_Pitch_Script_and_Demo.docx",
    )
    parser.add_argument(
        "--pdf",
        type=Path,
        default=DEFAULT_PKG_DIR / "02_Pitch_Script_and_Demo" / "BrailleBridge_APICTA_Pitch_Script_and_Demo.pdf",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    result = verify_script(args.docx, args.pdf)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(
            f"[verify_script] ok={result['ok']} spoken_words={result.get('spoken_words')} "
            f"end_sec={result.get('max_timestamp_sec')} close_sentences={result.get('closing_sentence_count')}"
        )
        for err in result["errors"]:
            print(f"  ERROR: {err}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
