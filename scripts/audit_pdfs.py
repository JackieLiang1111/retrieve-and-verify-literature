#!/usr/bin/env python3
"""Audit downloaded PDFs for basic validity, readability, and duplicates."""

from __future__ import annotations

import argparse
import csv
import hashlib
from pathlib import Path
from typing import Any


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_pdf(path: Path) -> dict[str, Any]:
    size = path.stat().st_size
    with path.open("rb") as handle:
        prefix = handle.read(1024)

    signature_valid = prefix.startswith(b"%PDF-")
    looks_like_html = b"<html" in prefix.lower() or b"<!doctype html" in prefix.lower()
    result: dict[str, Any] = {
        "filename": path.name,
        "absolute_path": str(path.resolve()),
        "bytes": size,
        "signature_valid": signature_valid,
        "looks_like_html": looks_like_html,
        "page_count": "",
        "encrypted": "",
        "metadata_title": "",
        "sha256": sha256(path),
        "status": "valid" if signature_valid else "invalid-signature",
        "error": "",
    }

    if not signature_valid:
        if looks_like_html:
            result["status"] = "html-or-login-page"
        return result

    try:
        from pypdf import PdfReader  # type: ignore

        reader = PdfReader(str(path), strict=False)
        result["encrypted"] = bool(reader.is_encrypted)
        if reader.is_encrypted:
            try:
                reader.decrypt("")
            except Exception:
                result["status"] = "encrypted-unreadable"
                return result
        result["page_count"] = len(reader.pages)
        metadata = reader.metadata
        if metadata:
            result["metadata_title"] = metadata.title or ""
        if len(reader.pages) == 0:
            result["status"] = "zero-pages"
        elif size < 10_000:
            result["status"] = "suspiciously-small"
    except ImportError:
        result["status"] = "signature-only-pypdf-unavailable"
    except Exception as exc:
        result["status"] = "pdf-read-error"
        result["error"] = f"{type(exc).__name__}: {exc}"

    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Directory containing downloaded PDFs")
    parser.add_argument("--output", type=Path, help="CSV output path")
    parser.add_argument("--no-recursive", action="store_true", help="Scan only the top directory")
    args = parser.parse_args()

    root = args.directory.resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    pattern = "*.pdf"
    paths = sorted(root.glob(pattern) if args.no_recursive else root.rglob(pattern))
    rows = [inspect_pdf(path) for path in paths]

    first_by_hash: dict[str, str] = {}
    for row in rows:
        digest = str(row["sha256"])
        if digest in first_by_hash:
            row["duplicate_of"] = first_by_hash[digest]
        else:
            row["duplicate_of"] = ""
            first_by_hash[digest] = str(row["absolute_path"])

    output = args.output or root / "pdf_audit.csv"
    fields = [
        "filename",
        "absolute_path",
        "bytes",
        "signature_valid",
        "looks_like_html",
        "page_count",
        "encrypted",
        "metadata_title",
        "sha256",
        "duplicate_of",
        "status",
        "error",
    ]
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    invalid = sum(row["status"] not in {"valid", "signature-only-pypdf-unavailable"} for row in rows)
    duplicates = sum(bool(row["duplicate_of"]) for row in rows)
    print(f"PDFs: {len(rows)}; flagged: {invalid}; duplicates: {duplicates}")
    print(f"Audit: {output.resolve()}")
    return 1 if invalid else 0


if __name__ == "__main__":
    raise SystemExit(main())
