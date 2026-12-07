#!/usr/bin/env python3
"""Dependency-free guard for AVELTRA's public media boundary."""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "01-approved-media" / "registry.csv"
MEDIA_ROOT = ROOT / "01-approved-media"
ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".mp4", ".mov"}
ALLOWED_TYPES = {"image", "video", "campaign"}
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
FORBIDDEN_PARTS = {
    "incoming", "draft", "drafts", "source", "sources", "private",
    "client", "clients", "wip", "unreviewed", "rejected", "raw"
}


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    raise SystemExit(1)


def main() -> None:
    if not REGISTRY.is_file():
        fail("missing 01-approved-media/registry.csv")

    entries: dict[str, dict[str, str]] = {}
    with REGISTRY.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"path", "status", "public_release", "approval_ref", "asset_type"}
        if not required.issubset(set(reader.fieldnames or [])):
            fail(f"registry must include columns: {', '.join(sorted(required))}")
        for row in reader:
            path = (row.get("path") or "").strip()
            if not path:
                fail("registry contains an empty path")
            if path in entries:
                fail(f"duplicate registry path: {path}")
            entries[path] = row

    for path, row in entries.items():
        rel = Path(path)
        if rel.is_absolute() or ".." in rel.parts:
            fail(f"unsafe registry path: {path}")
        if not path.startswith("01-approved-media/"):
            fail(f"registered asset is outside approved-media: {path}")
        if any(part.lower() in FORBIDDEN_PARTS for part in rel.parts):
            fail(f"forbidden path component: {path}")
        if row.get("status", "").strip() != "APPROVED":
            fail(f"asset is not APPROVED: {path}")
        if row.get("public_release", "").strip().lower() != "true":
            fail(f"asset is not cleared for public release: {path}")
        if not row.get("approval_ref", "").strip():
            fail(f"missing approval_ref: {path}")
        if row.get("asset_type", "").strip() not in ALLOWED_TYPES:
            fail(f"invalid asset_type: {path}")
        if not NAME_RE.fullmatch(rel.name):
            fail(f"filename must use lowercase ASCII and hyphens/underscores: {path}")
        if rel.suffix.lower() not in ALLOWED_EXTENSIONS:
            fail(f"unsupported media extension: {path}")
        if not (ROOT / rel).is_file():
            fail(f"registry points to missing file: {path}")

    actual = {
        p.relative_to(ROOT).as_posix()
        for p in MEDIA_ROOT.rglob("*")
        if p.is_file() and p.name != "registry.csv"
    }
    unregistered = actual - set(entries)
    missing = set(entries) - actual
    if unregistered:
        fail("unregistered files in approved-media: " + ", ".join(sorted(unregistered)))
    if missing:
        fail("registered files missing from approved-media: " + ", ".join(sorted(missing)))

    print(f"Public media validation passed: {len(entries)} registered approved asset(s).")


if __name__ == "__main__":
    main()
