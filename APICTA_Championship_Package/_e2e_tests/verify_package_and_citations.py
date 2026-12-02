"""Opaque-box E2E verifier for dual-location deliverable packaging and stale/legacy error checks."""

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
from bs4 import BeautifulSoup
from pptx import Presentation

from common import DEFAULT_DOWNLOADS_DIR, DEFAULT_PKG_DIR, EXPECTED_DELIVERABLES

_LEGACY_CONTEXT_RE = re.compile(
    r"\b(?:legacy|retired|replaced|previous(?:ly)?|earlier|old|superseded|formerly|historical|deprecated)\b",
    re.I,
)
_NEGATION_RE = re.compile(r"\b(?:not|never|no|without|instead\s+of|rather\s+than|untested|pending|zero)\b", re.I)


def _extract_text_from_deliverable(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".pptx":
        prs = Presentation(str(path))
        parts: list[str] = []
        for idx, slide in enumerate(prs.slides, start=1):
            parts.append(f"[Slide {idx}]")
            for shape in slide.shapes:
                if shape.has_table:
                    for row in shape.table.rows:
                        for cell in row.cells:
                            if cell.text.strip():
                                parts.append(cell.text.strip())
                elif getattr(shape, "has_text_frame", False):
                    t = shape.text_frame.text.strip()
                    if t:
                        parts.append(t)
            if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
                nt = slide.notes_slide.notes_text_frame.text.strip()
                if nt:
                    parts.append(nt)
        return "\n".join(parts)

    if ext == ".pdf":
        doc = fitz.open(str(path))
        txt = "\n".join(page.get_text("text") for page in doc)
        doc.close()
        return txt

    if ext == ".html":
        soup = BeautifulSoup(path.read_text(encoding="utf-8", errors="replace"), "lxml")
        for tag in soup(["script", "style"]):
            tag.decompose()
        return soup.get_text(" ", strip=True)

    if ext == ".docx":
        doc = docx.Document(str(path))
        parts = [p.text for p in doc.paragraphs if p.text.strip()]
        for t in doc.tables:
            for r in t.rows:
                for c in r.cells:
                    if c.text.strip():
                        parts.append(c.text.strip())
        return "\n".join(parts)

    if ext == ".xlsx":
        wb = openpyxl.load_workbook(str(path), data_only=False)
        parts = []
        for ws in wb.worksheets:
            for row in ws.iter_rows(values_only=True):
                for val in row:
                    if val is not None:
                        parts.append(str(val))
        return "\n".join(parts)

    return ""


def _scan_text_for_errors(rel_path: str, text: str) -> list[str]:
    findings: list[str] = []

    # 1. 180 ms chord window presented as current
    for m in re.finditer(r"\b180\s*ms\b", text, re.I):
        ctx = text[max(0, m.start() - 120) : min(len(text), m.end() + 120)]
        if not _LEGACY_CONTEXT_RE.search(ctx):
            findings.append(f"{rel_path}: Uncontextualized '180 ms' reference (must not be presented as current): '...{ctx}...'")

    # 2. ~52 WPM cap presented as current
    for m in re.finditer(r"~?\b52\s*WPM\b", text, re.I):
        ctx = text[max(0, m.start() - 120) : min(len(text), m.end() + 120)]
        if not _LEGACY_CONTEXT_RE.search(ctx):
            findings.append(f"{rel_path}: Uncontextualized '52 WPM' reference: '...{ctx}...'")

    # 3. $44,850 Perkins SMART math typo
    if re.search(r"\$?\b44,850\b", text):
        findings.append(f"{rel_path}: Contains stale '$44,850' comparison math typo (30 x $1,895 = $56,850).")

    # 4. Stale J4.19 pinout or old GPIO (SHIFT=23 or D1=12, D2=14)
    if re.search(r"\bJ4\.19\b", text):
        findings.append(f"{rel_path}: Contains stale 'J4.19' pinout (authoritative is J2.19).")
    if re.search(r"\bSHIFT\s*[=:]\s*(?:GPIO\s*)?23\b", text, re.I):
        findings.append(f"{rel_path}: Contains stale 'SHIFT = 23' GPIO mapping (authoritative is 32).")
    if re.search(r"\bD1\s*[=:]\s*(?:GPIO\s*)?12\b.{0,40}\bD2\s*[=:]\s*(?:GPIO\s*)?14\b", text, re.I | re.S):
        findings.append(f"{rel_path}: Contains stale 'D1=12, D2=14' GPIO mapping (authoritative is D1=14, D2=12).")

    # 5. 70% of revenue mischaracterization (must be 70% of surplus)
    for m in re.finditer(r"70\s*%\s+of\s+(?:gross\s+)?revenue", text, re.I):
        ctx = text[max(0, m.start() - 60) : min(len(text), m.end() + 60)]
        if not _NEGATION_RE.search(ctx):
            findings.append(f"{rel_path}: Misstates Impact Fund as '70% of revenue' instead of '70% of surplus': '...{ctx}...'")

    # 6. Placeholders
    for pat, label in (
        (r"\bTBD\b", "TBD"),
        (r"\bTODO\b", "TODO"),
        (r"Lorem\s+ipsum", "Lorem ipsum"),
        (r"\[INSERT\b", "[INSERT"),
        (r"\bPLACEHOLDER\b", "PLACEHOLDER"),
    ):
        if re.search(pat, text, re.I):
            findings.append(f"{rel_path}: Contains unfinished placeholder marker '{label}'.")

    # 7. False maturity claims for BB2 (40x25 built/shipped or Mini V0 blind-reader tested)
    for m in re.finditer(r"(?:BB2|BrailleBridge\s*2|Mini\s*V0).{0,60}blind[- ]reader\s+(?:tested|validated|evaluated)", text, re.I | re.S):
        ctx = text[max(0, m.start() - 40) : min(len(text), m.end() + 40)]
        if not _NEGATION_RE.search(ctx):
            findings.append(f"{rel_path}: Overstates BB2/Mini V0 as blind-reader tested: '...{ctx}...'")

    return findings


def verify_package_and_citations(
    pkg_dir: Path,
    downloads_dir: Path,
    skip_downloads: bool = False,
) -> dict[str, Any]:
    errors: list[str] = []
    files_checked: list[dict[str, Any]] = []

    for rel in EXPECTED_DELIVERABLES:
        src = pkg_dir / rel
        if not src.exists() or src.stat().st_size == 0:
            errors.append(f"Missing or empty deliverable in package dir: {src}")
            continue
        size_src = src.stat().st_size

        dl = downloads_dir / rel
        size_dl = None
        if not skip_downloads:
            if not dl.exists() or dl.stat().st_size == 0:
                errors.append(f"Missing or empty deliverable in Downloads dir: {dl}")
            else:
                size_dl = dl.stat().st_size
                if size_dl != size_src:
                    errors.append(f"Byte-size mismatch for {rel}: pkg={size_src} vs downloads={size_dl}")

        try:
            text = _extract_text_from_deliverable(src)
            scan_errors = _scan_text_for_errors(rel, text)
            errors.extend(scan_errors)
        except Exception as exc:
            errors.append(f"Failed to parse {rel} for citation scan: {exc}")

        files_checked.append({"file": rel, "pkg_bytes": size_src, "downloads_bytes": size_dl})

    if not skip_downloads and downloads_dir.exists():
        for forbidden in ("_e2e_tests", "_build"):
            if (downloads_dir / forbidden).exists():
                errors.append(f"Downloads mirror must NOT contain staging/test directory '{forbidden}': {downloads_dir / forbidden}")

    return {
        "check": "verify_package_and_citations",
        "ok": len(errors) == 0,
        "pkg_dir": str(pkg_dir),
        "downloads_dir": str(downloads_dir),
        "skip_downloads": skip_downloads,
        "files_checked": files_checked,
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify dual-location deliverables and scan for stale/legacy errors.")
    parser.add_argument("--pkg-dir", type=Path, default=DEFAULT_PKG_DIR)
    parser.add_argument("--downloads-dir", type=Path, default=DEFAULT_DOWNLOADS_DIR)
    parser.add_argument("--skip-downloads", action="store_true", help="Skip Downloads mirror check (for pre-M5 staging runs)")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    result = verify_package_and_citations(args.pkg_dir, args.downloads_dir, skip_downloads=args.skip_downloads)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(
            f"[verify_package_and_citations] ok={result['ok']} files={len(result['files_checked'])} "
            f"skip_downloads={args.skip_downloads}"
        )
        for err in result["errors"]:
            print(f"  ERROR: {err}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
