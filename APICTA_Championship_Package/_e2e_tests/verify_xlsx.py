"""Opaque-box E2E verifier for the 22-Country Asia-Pacific Expansion Workbook (.xlsx, .docx, .pdf)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import docx
import pymupdf as fitz
import openpyxl

from common import APAC_22_COUNTRIES, DEFAULT_PKG_DIR, match_country_name

_EXCEL_ERROR_TOKENS = {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!"}
_PLACEHOLDER_CELLS = {"", "tbd", "todo", "placeholder", "n/a", "none", "-"}


def _find_country_sheet(wb: openpyxl.Workbook):
    best_match = None
    best_count = -1
    for ws in wb.worksheets:
        # Scan first 15 rows for header row
        max_r = min(ws.max_row or 0, 15)
        for r in range(1, max_r + 1):
            row_vals = [str(ws.cell(r, c).value or "").strip() for c in range(1, (ws.max_column or 0) + 1)]
            # Must have at least 4 non-empty header columns and a Country/Economy column
            non_empty_cols = [idx + 1 for idx, v in enumerate(row_vals) if v]
            if len(non_empty_cols) < 4:
                continue
            country_col = None
            for idx, v in enumerate(row_vals):
                if re.search(r"\b(?:country|economy|nation|market)\b", v, re.I):
                    country_col = idx + 1
                    break
            if country_col is None:
                continue
            # Count distinct APAC countries below header
            found = set()
            for dr in range(r + 1, (ws.max_row or 0) + 1):
                cval = str(ws.cell(dr, country_col).value or "").strip()
                matched = match_country_name(cval)
                if matched:
                    found.add(matched)
            if len(found) > best_count:
                best_count = len(found)
                best_match = (ws, r, country_col, non_empty_cols)
    return best_match


def verify_xlsx(xlsx_path: Path, docx_path: Path, pdf_path: Path) -> dict[str, Any]:
    errors: list[str] = []

    for label, p in (("XLSX", xlsx_path), ("DOCX", docx_path), ("PDF", pdf_path)):
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"Missing or empty {label} counterpart: {p}")

    if errors:
        return {"check": "verify_xlsx", "ok": False, "errors": errors}

    wb_formulas = openpyxl.load_workbook(str(xlsx_path), data_only=False)
    wb_values = openpyxl.load_workbook(str(xlsx_path), data_only=True)

    # 1. Check live formulas and formula error tokens across entire workbook
    formula_cells: list[str] = []
    formula_errors: list[str] = []
    full_wb_text_parts: list[str] = []

    for ws in wb_formulas.worksheets:
        for row in ws.iter_rows(values_only=False):
            for cell in row:
                val = cell.value
                if val is None:
                    continue
                sval = str(val).strip()
                full_wb_text_parts.append(sval)
                if isinstance(val, str) and sval.startswith("="):
                    formula_cells.append(f"{ws.title}!{cell.coordinate}:{sval}")

    for ws in wb_values.worksheets:
        for row in ws.iter_rows(values_only=False):
            for cell in row:
                if cell.value is not None and str(cell.value).strip().upper() in _EXCEL_ERROR_TOKENS:
                    formula_errors.append(f"{ws.title}!{cell.coordinate}={cell.value}")

    if len(formula_cells) < 5:
        errors.append(f"Workbook has only {len(formula_cells)} live '=' formulas; expected >= 5 live formulas.")
    if formula_errors:
        errors.append(f"Workbook contains Excel formula evaluation errors: {formula_errors}")

    # 2. Locate 22-country table & verify 22 distinct rows, zero blanks, required columns
    found_sheet = _find_country_sheet(wb_formulas)
    matched_rows: list[tuple[int, str]] = []
    blank_cells: list[str] = []
    missing_citations: list[str] = []

    if not found_sheet:
        errors.append("Could not locate a 22-country Asia-Pacific table in any worksheet.")
    else:
        ws, header_row, country_col, active_cols = found_sheet
        min_col, max_col = min(active_cols), max(active_cols)
        headers = {c: str(ws.cell(header_row, c).value or "").strip() for c in range(min_col, max_col + 1) if ws.cell(header_row, c).value is not None}
        header_joined = " | ".join(headers.values()).lower()

        # Check required domain columns
        if not re.search(r"source|citation|ref", header_joined):
            errors.append(f"Country sheet '{ws.title}' missing explicit Source/Citation column in headers: {list(headers.values())}")
        if not re.search(r"braille|script|firmware|entry", header_joined):
            errors.append(f"Country sheet '{ws.title}' missing Braille Script / Firmware column in headers.")
        if not re.search(r"power|voltage|battery|jp1|j5", header_joined):
            errors.append(f"Country sheet '{ws.title}' missing Power / Battery / JP1-J5 adaptability column in headers.")
        if not re.search(r"ngo|ministry|partner|strategy|entry", header_joined):
            errors.append(f"Country sheet '{ws.title}' missing NGO / Ministry entry strategy column in headers.")

        source_cols = [c for c, h in headers.items() if re.search(r"source|citation|ref", h, re.I)]

        seen_countries: dict[str, int] = {}
        duplicate_countries: list[str] = []

        for r in range(header_row + 1, (ws.max_row or 0) + 1):
            c_raw = str(ws.cell(r, country_col).value or "").strip()
            if not c_raw:
                continue
            canonical = match_country_name(c_raw)
            if not canonical:
                continue
            if canonical in seen_countries:
                duplicate_countries.append(f"{canonical} (rows {seen_countries[canonical]} & {r})")
                continue
            seen_countries[canonical] = r
            matched_rows.append((r, canonical))

            # Zero blank cells across all header columns for this country row
            for c in headers:
                v = ws.cell(r, c).value
                sv = "" if v is None else str(v).strip()
                if not sv or sv.lower() in _PLACEHOLDER_CELLS:
                    blank_cells.append(f"{ws.title}!R{r}C{c} ({canonical} / {headers[c]})")

            # Verify explicit source citation on this row
            if source_cols:
                src_text = " ".join(str(ws.cell(r, sc).value or "").strip() for sc in source_cols)
                if not re.search(r"WHO|IAPB|VLEG|GBD|UNESCO|WIPO|BMJ|World Bank|BBS|Ministry|Census|Survey|Lancet|http", src_text, re.I):
                    missing_citations.append(f"{canonical}: '{src_text}'")

        expected_names = {c[0] for c in APAC_22_COUNTRIES}
        missing_names = sorted(expected_names - set(seen_countries.keys()))
        if missing_names:
            errors.append(f"Missing Asia-Pacific economies ({len(missing_names)}): {missing_names}")
        if duplicate_countries:
            errors.append(f"Duplicate country rows found: {duplicate_countries}")
        if len(seen_countries) != 22:
            errors.append(f"Found {len(seen_countries)} distinct APAC country rows; expected exactly 22.")
        if blank_cells:
            errors.append(f"Zero-blank check failed ({len(blank_cells)} blank/placeholder cells): {blank_cells[:10]}")
        if missing_citations:
            errors.append(f"Rows lacking recognized external citation ({len(missing_citations)}): {missing_citations[:10]}")

    wb_text_joined = "\n".join(full_wb_text_parts)
    if "JP1" not in wb_text_joined or "J5" not in wb_text_joined:
        errors.append("Workbook does not reference BB1 Wiring Board v4 JP1 / J5 power adaptability.")
    if "BrailleEntry" not in wb_text_joined and "braille" not in wb_text_joined.lower():
        errors.append("Workbook does not reference Braille script / BrailleEntry firmware compatibility.")

    # 3. Verify .docx & .pdf counterparts cover all 22 economies
    doc = docx.Document(str(docx_path))
    docx_text = "\n".join(
        [p.text for p in doc.paragraphs]
        + [c.text for t in doc.tables for r in t.rows for c in r.cells]
    )
    pdf_doc = fitz.open(str(pdf_path))
    pdf_text = "\n".join(page.get_text("text") for page in pdf_doc)
    pdf_doc.close()

    for label, txt in (("DOCX", docx_text), ("PDF", pdf_text)):
        low = txt.lower()
        missing_in_counterpart = []
        for canonical, aliases in APAC_22_COUNTRIES:
            if not any(re.search(rf"(?<![a-z]){re.escape(a)}(?![a-z])", low) for a in aliases):
                missing_in_counterpart.append(canonical)
        if missing_in_counterpart:
            errors.append(f"{label} counterpart missing economies: {missing_in_counterpart}")

    return {
        "check": "verify_xlsx",
        "ok": len(errors) == 0,
        "distinct_countries": len(matched_rows),
        "formula_count": len(formula_cells),
        "blank_cell_count": len(blank_cells),
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify 22-Country Asia-Pacific Expansion Workbook (.xlsx, .docx, .pdf).")
    parser.add_argument(
        "--xlsx",
        type=Path,
        default=DEFAULT_PKG_DIR / "03_AsiaPacific_Expansion" / "BrailleBridge_22_Country_AsiaPacific_Expansion.xlsx",
    )
    parser.add_argument(
        "--docx",
        type=Path,
        default=DEFAULT_PKG_DIR / "03_AsiaPacific_Expansion" / "BrailleBridge_22_Country_AsiaPacific_Expansion.docx",
    )
    parser.add_argument(
        "--pdf",
        type=Path,
        default=DEFAULT_PKG_DIR / "03_AsiaPacific_Expansion" / "BrailleBridge_22_Country_AsiaPacific_Expansion.pdf",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    result = verify_xlsx(args.xlsx, args.docx, args.pdf)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(
            f"[verify_xlsx] ok={result['ok']} countries={result.get('distinct_countries')} "
            f"formulas={result.get('formula_count')} blanks={result.get('blank_cell_count')}"
        )
        for err in result["errors"]:
            print(f"  ERROR: {err}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
