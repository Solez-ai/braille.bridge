"""Opaque-box E2E verifier for the Top 20 Ruthless APICTA Judge Q&A Cheat Sheet (.docx & .pdf)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import docx
import pymupdf as fitz
from pptx import Presentation

from common import DEFAULT_PKG_DIR, count_sentences, count_words, split_sentences

_Q_HEADER_RE = re.compile(
    r"^(?:Q\s*(\d{1,2})\s*[:.\-–—\)]|Question\s+(\d{1,2})\s*[:.\-–—]|(\d{1,2})\.\s+(?=[A-Z\"“']))",
    re.I,
)
_PUNCHY_LABEL_RE = re.compile(
    r"^(?:\(?a\)?\s*)?(?:1[- ]?sentence\s+(?:punchy\s+)?answer|punchy\s+(?:1[- ]?line\s+)?answer|direct\s+(?:1[- ]?line\s+)?answer|1[- ]?line\s+answer|short\s+answer)\s*[:\-–—]\s*(.*)$",
    re.I,
)
_EXPANDED_LABEL_RE = re.compile(
    r"^(?:\(?b\)?\s*)?(?:expanded(?:\s+evidence[- ]backed)?\s+answer|evidence[- ]backed\s+answer|detailed\s+answer|3[-–]4[- ]?(?:line|sentence)\s+answer)\s*[:\-–—]\s*(.*)$",
    re.I,
)
_APPENDIX_LABEL_RE = re.compile(
    r"^(?:\(?c\)?\s*)?(?:appendix\s+slide(?:\s+id)?|slide\s+(?:jump|ref(?:erence)?|id)|jump\s+to|backup\s+slide)\s*[:\-–—]\s*(.*)$",
    re.I,
)
_COMPOSURE_LABEL_RE = re.compile(
    r"^(?:\(?d\)?\s*)?(?:judge\s+(?:psychology|composure)(?:\s*/\s*(?:composure|psychology))?(?:\s+notes?)?|composure(?:\s+notes?)?|psychology(?:\s+notes?)?|delivery\s+notes?)\s*[:\-–—]\s*(.*)$",
    re.I,
)
_APPENDIX_ID_RE = re.compile(r"\b(?:A(\d{1,2})|Slide\s+(\d{2})|Appendix\s+(\d{1,2}))\b", re.I)


def _iter_docx_lines_in_order(doc: docx.Document) -> list[str]:
    lines: list[str] = []
    # Walk document body children in XML order so paragraphs & tables stay interleaved
    para_map = {p._element: p for p in doc.paragraphs}
    table_map = {t._element: t for t in doc.tables}
    for child in doc.element.body:
        if child in para_map:
            txt = para_map[child].text.strip()
            if txt:
                lines.append(txt)
        elif child in table_map:
            tbl = table_map[child]
            for row in tbl.rows:
                cells = [c.text.strip() for c in row.cells]
                # Deduplicate horizontally merged cells while preserving order
                dedup: list[str] = []
                for c in cells:
                    if c and (not dedup or c != dedup[-1]):
                        dedup.append(c)
                if not dedup:
                    continue
                # If a single row holds a full Q&A record across columns, emit each cell line
                for cell_txt in dedup:
                    for sub in cell_txt.splitlines():
                        s = sub.strip()
                        if s:
                            lines.append(s)
    return lines


def _parse_questions(lines: list[str]) -> dict[int, list[str]]:
    questions: dict[int, list[str]] = {}
    current_num: int | None = None
    for line in lines:
        m = _Q_HEADER_RE.match(line)
        if m:
            num_str = next(g for g in m.groups() if g is not None)
            q_num = int(num_str)
            if 1 <= q_num <= 25:
                current_num = q_num
                questions.setdefault(current_num, []).append(line)
                continue
        if current_num is not None:
            questions[current_num].append(line)
    return questions


def _extract_field(block_lines: list[str], label_re: re.Pattern[str], all_label_res: list[re.Pattern[str]]) -> str:
    captured: list[str] = []
    active = False
    for line in block_lines:
        m = label_re.match(line)
        if m:
            active = True
            rest = m.group(1).strip()
            if rest:
                captured.append(rest)
            continue
        if active:
            if any(other.match(line) for other in all_label_res if other is not label_re) or _Q_HEADER_RE.match(line):
                break
            captured.append(line)
    return " ".join(captured).strip()


def verify_qa(docx_path: Path, pdf_path: Path, max_appendix_count: int = 7) -> dict[str, Any]:
    errors: list[str] = []

    if not docx_path.exists() or docx_path.stat().st_size == 0:
        return {"check": "verify_qa", "ok": False, "errors": [f"Missing or empty DOCX: {docx_path}"]}
    if not pdf_path.exists() or pdf_path.stat().st_size == 0:
        return {"check": "verify_qa", "ok": False, "errors": [f"Missing or empty PDF: {pdf_path}"]}

    doc = docx.Document(str(docx_path))
    lines = _iter_docx_lines_in_order(doc)
    full_text = "\n".join(lines)

    pdf_doc = fitz.open(str(pdf_path))
    pdf_text = "\n".join(page.get_text("text") for page in pdf_doc)
    pdf_doc.close()
    if count_words(pdf_text) < 500:
        errors.append(f"Q&A PDF text too short ({count_words(pdf_text)} words).")

    parsed = _parse_questions(lines)
    q_nums = sorted(parsed.keys())
    if q_nums != list(range(1, 21)):
        errors.append(f"Expected exactly 20 numbered questions (1..20); found {q_nums}.")

    all_label_res = [_PUNCHY_LABEL_RE, _EXPANDED_LABEL_RE, _APPENDIX_LABEL_RE, _COMPOSURE_LABEL_RE]
    valid_max_slide = 15 + max(max_appendix_count, 6)

    per_question: list[dict[str, Any]] = []
    for q_num in range(1, 21):
        if q_num not in parsed:
            continue
        block = parsed[q_num]
        block_joined = "\n".join(block)

        punchy = _extract_field(block, _PUNCHY_LABEL_RE, all_label_res)
        expanded = _extract_field(block, _EXPANDED_LABEL_RE, all_label_res)
        appendix_raw = _extract_field(block, _APPENDIX_LABEL_RE, all_label_res) or block_joined
        composure = _extract_field(block, _COMPOSURE_LABEL_RE, all_label_res)

        if not punchy:
            errors.append(f"Q{q_num}: Missing 1-sentence punchy answer.")
            p_sents = 0
        else:
            p_sents = count_sentences(punchy)
            if p_sents != 1:
                errors.append(f"Q{q_num}: Punchy answer has {p_sents} sentences (expected exactly 1): {split_sentences(punchy)}")

        if not expanded:
            errors.append(f"Q{q_num}: Missing expanded evidence-backed answer.")
            e_sents = 0
        else:
            e_sents = count_sentences(expanded)
            if not (1 <= e_sents <= 4):
                errors.append(f"Q{q_num}: Expanded answer has {e_sents} sentences (expected 1-4): {split_sentences(expanded)}")

        # Valid Appendix Slide ID (A1..AN or Slide 16..valid_max_slide or Appendix 1..N)
        valid_ids: list[str] = []
        invalid_ids: list[str] = []
        for m in _APPENDIX_ID_RE.finditer(appendix_raw):
            a_num, s_num, app_num = m.groups()
            if a_num is not None:
                n = int(a_num)
                if 1 <= n <= max_appendix_count:
                    valid_ids.append(f"A{n}")
                else:
                    invalid_ids.append(f"A{n}")
            elif s_num is not None:
                n = int(s_num)
                if 16 <= n <= valid_max_slide:
                    valid_ids.append(f"Slide {n}")
                else:
                    invalid_ids.append(f"Slide {n}")
            elif app_num is not None:
                n = int(app_num)
                if 1 <= n <= max_appendix_count:
                    valid_ids.append(f"Appendix {n}")
                else:
                    invalid_ids.append(f"Appendix {n}")

        if not valid_ids:
            errors.append(f"Q{q_num}: Missing valid Appendix Slide ID (A1-A{max_appendix_count} / Slide 16-{valid_max_slide}). Found invalid={invalid_ids}")
        elif invalid_ids:
            errors.append(f"Q{q_num}: Contains out-of-range Appendix Slide ID(s): {invalid_ids}")

        if not composure or len(composure) < 10:
            errors.append(f"Q{q_num}: Missing or empty Judge composure/psychology note.")

        per_question.append(
            {
                "q": q_num,
                "punchy_sentences": p_sents,
                "expanded_sentences": e_sents,
                "appendix_ids": valid_ids,
                "has_composure": bool(composure and len(composure) >= 10),
            }
        )

    # Mandatory topic coverage across the 20 Q&As
    low_full = full_text.lower()
    for topic, pat in (
        ("BERDO", r"\bberdo\b"),
        ("Dhaka University", r"dhaka\s+university"),
        ("Sightsavers", r"sightsavers"),
        ("BrailleBridge 2 / Mini V0", r"(?:braillebridge\s*2|mini\s*v0)"),
        ("Buy-to-Give", r"buy[- ]to[- ]give"),
        ("Bangla Braille", r"bangla"),
        ("Exam / cheating security", r"\bexam"),
        ("Multi-ESP32 / BLE interference", r"(?:bluetooth|ble|multi[- ]?esp32)"),
        ("Open-source / Apache / IP", r"(?:apache|open[- ]?source|patent|trademark)"),
    ):
        if not re.search(pat, low_full, re.I):
            errors.append(f"Q&A Cheat Sheet missing mandatory APICTA topic coverage: {topic}")

    return {
        "check": "verify_qa",
        "ok": len(errors) == 0,
        "question_count": len(q_nums),
        "questions": per_question,
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Top 20 APICTA Judge Q&A Cheat Sheet (.docx & .pdf).")
    parser.add_argument(
        "--docx",
        type=Path,
        default=DEFAULT_PKG_DIR / "04_Judge_QA_CheatSheet" / "BrailleBridge_Top20_APICTA_Judge_QA.docx",
    )
    parser.add_argument(
        "--pdf",
        type=Path,
        default=DEFAULT_PKG_DIR / "04_Judge_QA_CheatSheet" / "BrailleBridge_Top20_APICTA_Judge_QA.pdf",
    )
    parser.add_argument(
        "--pptx",
        type=Path,
        default=None,
        help="Optional deck .pptx path to dynamically determine exact appendix slide count (default 7 -> A1-A7 / Slide 16-22)",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    max_app = 7
    if args.pptx and args.pptx.exists():
        prs = Presentation(str(args.pptx))
        if len(prs.slides) > 15:
            max_app = len(prs.slides) - 15

    result = verify_qa(args.docx, args.pdf, max_appendix_count=max_app)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"[verify_qa] ok={result['ok']} questions={result.get('question_count')}")
        for err in result["errors"]:
            print(f"  ERROR: {err}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
