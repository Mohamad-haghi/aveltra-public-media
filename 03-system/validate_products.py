#!/usr/bin/env python3
"""Dependency-free integrity checks for AVELTRA Public Media."""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PRODUCT_ROOT = ROOT / "01-products"
REGISTRY = PRODUCT_ROOT / "registry.csv"
PUBLICATIONS = ROOT / "02-publication-records" / "publications.csv"
APPROVALS = ROOT / "02-publication-records" / "release-approvals.csv"

PRODUCT_FIELDS = {
    "product_id", "asset_id", "product_name", "product_type", "version",
    "asset_path", "release_status", "approval_ref", "source_ref",
    "created_at", "updated_at", "slide_order",
}
PUBLICATION_FIELDS = {
    "publication_record_id", "product_id", "product_version", "platform",
    "publication_id", "publication_url", "published_at",
    "publication_status", "notes",
}
APPROVAL_FIELDS = {
    "approval_id", "product_id", "product_version", "reviewer", "decision",
    "visual_qc", "technical_qc", "factual_qc", "brand_qc", "rights_qc",
    "privacy_qc", "evidence_ref", "approved_at", "visual_qc_reason",
    "machine_visual_qc_ref", "authorization_policy_id", "notes",
}
QC_VALUES = {"PASS", "FAIL", "NA"}
MACHINE_VISUAL_QC_REQUIRED_CHECKS = {
    "asset_hashes", "media_decode", "dimensions", "brand_policy",
    "layout_bounds", "text_overflow", "technical_qc", "rights_clearance",
}
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
GIT_SHA_RE = re.compile(r"^[0-9a-f]{40}$")
PRODUCT_TYPES = {"image", "reel", "story", "carousel"}
RELEASE_STATES = {"RELEASED", "LEGACY_RELEASED", "STANDING_AUTHORIZED_RELEASE", "AUTOMATION_AUTHORIZED_RELEASE"}
STANDING_AUTHORIZATION = "standing-owner-authorization-v1"
AUTOMATION_AUTHORIZATION = "aveltra-standing-automation-transfer-v1"
PUBLICATION_STATES = {"DRAFT", "PUBLISHED", "FAILED", "REMOVED", "UNKNOWN"}
EXTENSIONS = {
    "image": {".png", ".jpg", ".jpeg", ".webp"},
    "reel": {".mp4", ".mov"},
    "story": {".png", ".jpg", ".jpeg", ".webp", ".mp4", ".mov"},
    "carousel": {".png", ".jpg", ".jpeg", ".webp"},
}
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
ASSET_ID_RE = re.compile(r"^asset-[0-9]{4,}$")
VERSION_RE = re.compile(r"^[0-9]+\.[0-9]+(?:\.[0-9]+)?$")
PLATFORM_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
TYPE_PREFIXES = {
    "image": "01-products/images/",
    "reel": "01-products/reels/",
    "story": "01-products/stories/",
    "carousel": "01-products/carousels/",
}
LEGACY_APPROVAL = "legacy-approved-exports"
errors: list[str] = []
warnings: list[str] = []


def error(message: str) -> None:
    errors.append(message)


def valid_iso_date(value: str) -> bool:
    """Accept a real ISO calendar date or ISO-8601 datetime."""
    try:
        if len(value) == 10:
            date.fromisoformat(value)
        else:
            datetime.fromisoformat(value.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def read_csv(path: Path, required: set[str]) -> list[dict[str, str]]:
    if not path.is_file():
        error(f"missing required file: {path.relative_to(ROOT)}")
        return []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = required - fields
        if missing:
            error(f"{path.relative_to(ROOT)} missing columns: {', '.join(sorted(missing))}")
            return []
        return list(reader)


def safe_repo_path(value: str) -> Path | None:
    if not value or "\\" in value:
        return None
    path = Path(value)
    if path.is_absolute() or ".." in path.parts or path.as_posix() != value:
        return None
    if not value.startswith("01-products/"):
        return None
    return path



def safe_machine_visual_qc_path(value: str) -> Path | None:
    if not value or "\\" in value:
        return None
    path = Path(value)
    if path.is_absolute() or ".." in path.parts or path.as_posix() != value:
        return None
    if not value.startswith("02-publication-records/evidence/visual-qc/"):
        return None
    if path.suffix.lower() != ".json":
        return None
    return path


def load_machine_visual_qc_receipt(line: int, approval: dict[str, str]) -> dict | None:
    reference = (approval.get("machine_visual_qc_ref") or "").strip()
    relative = safe_machine_visual_qc_path(reference)
    if relative is None:
        error(f"approval line {line}: unsafe or out-of-scope machine_visual_qc_ref {reference}")
        return None
    path = ROOT / relative
    if not path.is_file():
        error(f"approval line {line}: machine visual/brand QC receipt is missing: {reference}")
        return None
    try:
        receipt = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        error(f"approval line {line}: invalid machine visual/brand QC receipt {reference}: {exc}")
        return None
    if not isinstance(receipt, dict):
        error(f"approval line {line}: machine visual/brand QC receipt must be a JSON object")
        return None

    expected = {
        "schema_version": "1.0",
        "receipt_type": "machine_visual_brand_qc",
        "result": "PASS",
        "visual_qc": "PASS",
        "brand_qc": "PASS",
    }
    for field, value in expected.items():
        if receipt.get(field) != value:
            error(f"approval line {line}: machine visual/brand QC receipt requires {field}={value}")

    if receipt.get("product_id") != (approval.get("product_id") or "").strip():
        error(f"approval line {line}: machine visual/brand QC receipt product_id does not match approval")
    if receipt.get("product_version") != (approval.get("product_version") or "").strip():
        error(f"approval line {line}: machine visual/brand QC receipt product_version does not match approval")
    if receipt.get("product_type") not in PRODUCT_TYPES:
        error(f"approval line {line}: machine visual/brand QC receipt has invalid product_type")
    if not (receipt.get("renderer") or "").strip():
        error(f"approval line {line}: machine visual/brand QC receipt requires renderer")
    if not GIT_SHA_RE.fullmatch(str(receipt.get("source_commit") or "")):
        error(f"approval line {line}: machine visual/brand QC receipt requires a full source_commit SHA")
    if not str(receipt.get("workflow_run_id") or "").isdigit():
        error(f"approval line {line}: machine visual/brand QC receipt requires numeric workflow_run_id")
    if not valid_iso_date(str(receipt.get("created_at") or "")):
        error(f"approval line {line}: machine visual/brand QC receipt requires a valid created_at")

    checks = receipt.get("checks")
    if not isinstance(checks, dict):
        error(f"approval line {line}: machine visual/brand QC receipt checks must be an object")
    else:
        missing_checks = MACHINE_VISUAL_QC_REQUIRED_CHECKS - set(checks)
        if missing_checks:
            error(
                f"approval line {line}: machine visual/brand QC receipt missing checks: "
                + ", ".join(sorted(missing_checks))
            )
        failed_checks = [name for name, value in checks.items() if value != "PASS"]
        if failed_checks:
            error(
                f"approval line {line}: machine visual/brand QC checks must all be PASS: "
                + ", ".join(sorted(failed_checks))
            )

    assets = receipt.get("assets")
    normalized_assets = []
    if not isinstance(assets, list) or not assets:
        error(f"approval line {line}: machine visual/brand QC receipt requires a non-empty assets list")
    else:
        seen_ids: set[str] = set()
        seen_paths: set[str] = set()
        for index, item in enumerate(assets, start=1):
            if not isinstance(item, dict):
                error(f"approval line {line}: receipt asset {index} must be an object")
                continue
            asset_id = str(item.get("asset_id") or "")
            asset_path = str(item.get("asset_path") or "")
            digest = str(item.get("sha256") or "")
            slide_order = item.get("slide_order")
            if not ASSET_ID_RE.fullmatch(asset_id):
                error(f"approval line {line}: receipt asset {index} has invalid asset_id")
            if safe_repo_path(asset_path) is None:
                error(f"approval line {line}: receipt asset {index} has unsafe asset_path {asset_path}")
            if not SHA256_RE.fullmatch(digest):
                error(f"approval line {line}: receipt asset {index} has invalid sha256")
            if asset_id in seen_ids or asset_path in seen_paths:
                error(f"approval line {line}: duplicate asset in machine visual/brand QC receipt")
            seen_ids.add(asset_id)
            seen_paths.add(asset_path)
            if slide_order is not None:
                try:
                    slide_order = int(slide_order)
                    if slide_order < 1:
                        raise ValueError
                except (TypeError, ValueError):
                    error(f"approval line {line}: receipt asset {index} has invalid slide_order")
                    slide_order = None
            normalized_assets.append({
                "asset_id": asset_id,
                "asset_path": asset_path,
                "sha256": digest,
                "slide_order": slide_order,
            })
    receipt["assets"] = normalized_assets
    return receipt


def main() -> int:
    errors.clear()
    warnings.clear()
    rows = read_csv(REGISTRY, PRODUCT_FIELDS)
    approval_rows = read_csv(APPROVALS, APPROVAL_FIELDS)
    approvals: dict[str, dict[str, str]] = {}
    approval_versions: dict[tuple[str, str], str] = {}
    pending_machine_receipts: list[tuple[int, str, str, dict]] = []
    for line, approval in enumerate(approval_rows, start=2):
        approval_id = (approval.get("approval_id") or "").strip()
        if not approval_id or not ID_RE.fullmatch(approval_id):
            error(f"approval line {line}: missing or invalid approval_id {approval_id}")
        if approval_id in approvals:
            error(f"approval line {line}: duplicate approval_id {approval_id}")
        approvals[approval_id] = approval
        approval_product = (approval.get("product_id") or "").strip()
        approval_version = (approval.get("product_version") or "").strip()
        if not approval_product or not approval_version:
            error(f"approval line {line}: product_id and product_version are required")
        if approval_product and not ID_RE.fullmatch(approval_product):
            error(f"approval line {line}: invalid product_id {approval_product}")
        if approval_version and not VERSION_RE.fullmatch(approval_version):
            error(f"approval line {line}: invalid product_version {approval_version}")
        approval_key = (approval_product, approval_version)
        if approval_key in approval_versions:
            error(
                f"approval line {line}: duplicate approval record for "
                f"{approval_product} version {approval_version} "
                f"(already recorded as {approval_versions[approval_key]})"
            )
        else:
            approval_versions[approval_key] = approval_id
        if not (approval.get("reviewer") or "").strip():
            error(f"approval line {line}: reviewer is required")
        decision = approval.get("decision", "").strip()
        if decision not in {"APPROVED", "REJECTED", "REVOKED", "AUTOMATED_RELEASE"}:
            error(f"approval line {line}: invalid decision {approval.get('decision', '')}")
        for field in ("visual_qc", "technical_qc", "factual_qc", "brand_qc", "rights_qc", "privacy_qc"):
            if (approval.get(field) or "").strip() not in QC_VALUES:
                error(f"approval line {line}: {field} must be PASS, FAIL or NA")
        for field in ("technical_qc", "brand_qc", "rights_qc"):
            if (approval.get(field) or "").strip() != "PASS":
                if decision in {"APPROVED", "AUTOMATED_RELEASE"}:
                    error(f"approval line {line}: APPROVED requires {field}=PASS")
        if decision == "AUTOMATED_RELEASE":
            policy_ref = (approval.get("evidence_ref") or "").strip()
            if (approval.get("reviewer") or "").strip() != "AVELTRA_AUTOMATION":
                error(f"approval line {line}: AUTOMATED_RELEASE reviewer must be AVELTRA_AUTOMATION")
            if not re.fullmatch(r"https://github[.]com/Mohamad-haghi/aveltra-media/blob/[a-f0-9]{40}/docs/AVELTRA-AUTOMATION-TRANSFER-POLICY[.]md", policy_ref):
                error(f"approval line {line}: AUTOMATED_RELEASE requires the exact standing automation policy evidence URL")
            if (approval.get("authorization_policy_id") or "").strip() != AUTOMATION_AUTHORIZATION:
                error(f"approval line {line}: AUTOMATED_RELEASE requires authorization_policy_id={AUTOMATION_AUTHORIZATION}")
        if decision in {"APPROVED", "AUTOMATED_RELEASE"}:
            visual_qc = (approval.get("visual_qc") or "").strip()
            visual_qc_reason = (approval.get("visual_qc_reason") or "").strip()
            machine_visual_qc_ref = (approval.get("machine_visual_qc_ref") or "").strip()
            if visual_qc == "NA":
                if not visual_qc_reason:
                    error(f"approval line {line}: visual_qc=NA requires an explicit visual_qc_reason")
                if not machine_visual_qc_ref:
                    error(f"approval line {line}: visual_qc=NA requires machine_visual_qc_ref")
                else:
                    receipt = load_machine_visual_qc_receipt(line, approval)
                    if receipt is not None:
                        pending_machine_receipts.append((
                            line,
                            (approval.get("product_id") or "").strip(),
                            (approval.get("product_version") or "").strip(),
                            receipt,
                        ))
            elif visual_qc != "PASS":
                error(f"approval line {line}: APPROVED requires visual_qc=PASS or NA with a valid machine receipt")
            elif visual_qc_reason or machine_visual_qc_ref:
                error(f"approval line {line}: visual_qc_reason and machine_visual_qc_ref are only valid when visual_qc=NA")
            if not (approval.get("reviewer") or "").strip():
                error(f"approval line {line}: APPROVED requires reviewer")
            if not (approval.get("evidence_ref") or "").strip():
                error(f"approval line {line}: APPROVED requires evidence_ref")
            if not valid_iso_date((approval.get("approved_at") or "").strip()):
                error(f"approval line {line}: APPROVED requires a valid approved_at date/time")
            if approval.get("factual_qc", "").strip() not in {"PASS", "NA"} or approval.get("privacy_qc", "").strip() not in {"PASS", "NA"}:
                error(f"approval line {line}: APPROVED requires factual_qc and privacy_qc to be PASS or justified NA")
            if (approval.get("factual_qc", "").strip() == "NA" or approval.get("privacy_qc", "").strip() == "NA") and not (approval.get("notes") or "").strip():
                error(f"approval line {line}: explain every NA result in notes")
    asset_ids: set[str] = set()
    asset_paths: set[str] = set()
    product_meta: dict[str, tuple[str, str]] = {}
    version_meta: dict[tuple[str, str], tuple[str, str]] = {}
    carousel_orders: dict[tuple[str, str], set[int]] = defaultdict(set)
    product_versions: dict[str, set[str]] = defaultdict(set)
    product_ids: set[str] = set()
    hashes: dict[str, str] = {}
    assets_by_version: dict[tuple[str, str], list[dict]] = defaultdict(list)

    for line, row in enumerate(rows, start=2):
        product_id = (row.get("product_id") or "").strip()
        asset_id = (row.get("asset_id") or "").strip()
        name = (row.get("product_name") or "").strip()
        product_type = (row.get("product_type") or "").strip()
        version = (row.get("version") or "").strip()
        asset_path = (row.get("asset_path") or "").strip()
        release_status = (row.get("release_status") or "").strip()
        approval_ref = (row.get("approval_ref") or "").strip()
        source_ref = (row.get("source_ref") or "").strip()
        slide_order = (row.get("slide_order") or "").strip()

        if not product_id or not asset_id or not name or not version:
            error(f"registry line {line}: product identity, name and version are required")
        if product_id and not ID_RE.fullmatch(product_id):
            error(f"registry line {line}: invalid product_id {product_id}")
        if asset_id and not ASSET_ID_RE.fullmatch(asset_id):
            error(f"registry line {line}: invalid asset_id {asset_id}")
        if version and not VERSION_RE.fullmatch(version):
            error(f"registry line {line}: invalid version {version}")
        if asset_id in asset_ids:
            error(f"registry line {line}: duplicate asset_id {asset_id}")
        asset_ids.add(asset_id)
        if product_id:
            product_ids.add(product_id)
            if version:
                product_versions[product_id].add(version)

        if asset_path in asset_paths:
            error(f"registry line {line}: duplicate asset_path {asset_path}")
        asset_paths.add(asset_path)

        rel = safe_repo_path(asset_path)
        if rel is None:
            error(f"registry line {line}: unsafe or out-of-scope asset_path {asset_path}")
            continue

        if not NAME_RE.fullmatch(rel.name):
            error(f"registry line {line}: invalid filename {asset_path}")
        if product_type not in PRODUCT_TYPES:
            error(f"registry line {line}: invalid product_type {product_type}")
        elif rel.suffix.lower() not in EXTENSIONS[product_type]:
            error(f"registry line {line}: extension does not match product_type: {asset_path}")
        if product_type in TYPE_PREFIXES and not asset_path.startswith(TYPE_PREFIXES[product_type]):
            error(f"registry line {line}: asset_path does not match product_type {product_type}: {asset_path}")

        if release_status not in RELEASE_STATES:
            error(f"registry line {line}: invalid release_status {release_status}")
        if not approval_ref:
            error(f"registry line {line}: missing approval_ref for {asset_path}")
        if release_status == "LEGACY_RELEASED" and approval_ref != LEGACY_APPROVAL:
            error(f"registry line {line}: legacy release must use {LEGACY_APPROVAL}")
        if release_status == "RELEASED" and approval_ref in {LEGACY_APPROVAL, STANDING_AUTHORIZATION}:
            error(f"registry line {line}: RELEASED requires a product-specific approval reference")
        if release_status == "LEGACY_RELEASED" and not source_ref:
            error(f"registry line {line}: legacy release requires a migration source reference")
        if release_status == "AUTOMATION_AUTHORIZED_RELEASE":
            if not source_ref.startswith("aveltra-media:"):
                error(f"registry line {line}: automation-authorized release requires private source provenance")
        if release_status == "STANDING_AUTHORIZED_RELEASE":
            if approval_ref != STANDING_AUTHORIZATION:
                error(f"registry line {line}: standing-authorized release must use {STANDING_AUTHORIZATION}")
            if product_type != "image" or not asset_path.startswith("01-products/images/instagram/"):
                error(f"registry line {line}: standing authorization is limited to Instagram Feed image assets")
            if not source_ref.startswith("aveltra-media:"):
                error(f"registry line {line}: standing-authorized release requires private source provenance")
        if release_status in {"RELEASED", "AUTOMATION_AUTHORIZED_RELEASE"}:
            approval = approvals.get(approval_ref)
            if approval is None:
                error(f"registry line {line}: RELEASED asset must reference an approval record: {approval_ref}")
            else:
                expected_decision = "AUTOMATED_RELEASE" if release_status == "AUTOMATION_AUTHORIZED_RELEASE" else "APPROVED"
                if approval.get("decision", "").strip() != expected_decision:
                    error(f"registry line {line}: authorization record {approval_ref} is not {expected_decision}")
                if release_status == "AUTOMATION_AUTHORIZED_RELEASE" and (approval.get("authorization_policy_id") or "").strip() != AUTOMATION_AUTHORIZATION:
                    error(f"registry line {line}: automated release record must use {AUTOMATION_AUTHORIZATION}")
                if (approval.get("product_id") or "").strip() != product_id or (approval.get("product_version") or "").strip() != version:
                    error(f"registry line {line}: approval record {approval_ref} does not match product/version {product_id}/{version}")

        for date_field in ("created_at", "updated_at"):
            value = (row.get(date_field) or "").strip()
            if value and not valid_iso_date(value):
                error(f"registry line {line}: invalid {date_field} value {value}")

        base_meta = (name, product_type)
        previous = product_meta.setdefault(product_id, base_meta)
        if previous != base_meta:
            error(f"registry line {line}: inconsistent identity metadata for product_id {product_id}")

        version_key = (product_id, version)
        release_meta = (release_status, approval_ref)
        previous_version_meta = version_meta.setdefault(version_key, release_meta)
        if previous_version_meta != release_meta:
            error(f"registry line {line}: inconsistent release metadata for {product_id} version {version}")

        if product_type == "carousel":
            try:
                order = int(slide_order)
                if order < 1:
                    raise ValueError
            except ValueError:
                error(f"registry line {line}: carousel slide_order must be a positive integer")
            else:
                if order in carousel_orders[version_key]:
                    error(f"registry line {line}: duplicate carousel slide_order {order} for {product_id} version {version}")
                carousel_orders[version_key].add(order)
        elif slide_order:
            error(f"registry line {line}: slide_order must be blank for non-carousel products")

        full_path = ROOT / rel
        if not full_path.is_file():
            error(f"registry line {line}: registered file is missing: {asset_path}")
        else:
            digest = hashlib.sha256(full_path.read_bytes()).hexdigest()
            assets_by_version[version_key].append({
                "asset_id": asset_id,
                "asset_path": asset_path,
                "sha256": digest,
                "slide_order": int(slide_order) if product_type == "carousel" and slide_order.isdigit() else None,
            })
            if digest in hashes:
                warnings.append(f"byte-identical assets: {hashes[digest]} and {asset_path}")
            else:
                hashes[digest] = asset_path


    for line, product_id, version, receipt in pending_machine_receipts:
        meta = product_meta.get(product_id)
        if meta is None:
            error(f"approval line {line}: machine visual/brand QC receipt references unknown product {product_id}")
            continue
        if receipt.get("product_type") != meta[1]:
            error(f"approval line {line}: machine visual/brand QC receipt product_type does not match registry")
        expected_assets = sorted(
            assets_by_version.get((product_id, version), []),
            key=lambda item: item["asset_path"],
        )
        actual_assets = sorted(
            receipt.get("assets", []),
            key=lambda item: item["asset_path"],
        )
        if actual_assets != expected_assets:
            error(
                f"approval line {line}: machine visual/brand QC receipt asset manifest "
                f"does not match registry hashes for {product_id} version {version}"
            )

    for (product_id, version), orders in carousel_orders.items():
        expected = set(range(1, len(orders) + 1))
        if orders != expected:
            error(
                f"carousel {product_id} version {version}: slide_order must be contiguous "
                f"from 1 to {len(orders)}; found {sorted(orders)}"
            )

    actual = {
        path.relative_to(ROOT).as_posix()
        for path in PRODUCT_ROOT.rglob("*")
        if path.is_file() and path != REGISTRY
    }
    unregistered = actual - asset_paths
    missing = asset_paths - actual
    if unregistered:
        error("unregistered files under 01-products: " + ", ".join(sorted(unregistered)))
    if missing:
        error("registry paths absent from product directory: " + ", ".join(sorted(missing)))

    publication_rows = read_csv(PUBLICATIONS, PUBLICATION_FIELDS)
    publication_ids: set[str] = set()
    platform_publication_ids: set[tuple[str, str]] = set()
    for line, row in enumerate(publication_rows, start=2):
        record_id = (row.get("publication_record_id") or "").strip()
        product_id = (row.get("product_id") or "").strip()
        product_version = (row.get("product_version") or "").strip()
        platform = (row.get("platform") or "").strip()
        state = (row.get("publication_status") or "").strip()
        publication_id = (row.get("publication_id") or "").strip()
        publication_url = (row.get("publication_url") or "").strip()
        published_at = (row.get("published_at") or "").strip()

        if not record_id or not product_id or not product_version or not platform:
            error(f"publication line {line}: record ID, product ID, product version and platform are required")
        if record_id and not ID_RE.fullmatch(record_id):
            error(f"publication line {line}: invalid publication_record_id {record_id}")
        if platform and not PLATFORM_RE.fullmatch(platform):
            error(f"publication line {line}: invalid platform {platform}")
        if record_id in publication_ids:
            error(f"publication line {line}: duplicate publication_record_id {record_id}")
        publication_ids.add(record_id)
        if product_id not in product_ids:
            error(f"publication line {line}: unknown product_id {product_id}")
        elif product_version not in product_versions[product_id]:
            error(f"publication line {line}: unknown version {product_version} for product_id {product_id}")
        if state not in PUBLICATION_STATES:
            error(f"publication line {line}: invalid publication_status {state}")
        if publication_id:
            platform_key = (platform.lower(), publication_id)
            if platform_key in platform_publication_ids:
                error(f"publication line {line}: duplicate platform publication ID {platform_key}")
            platform_publication_ids.add(platform_key)
        if publication_url:
            parsed_url = urlsplit(publication_url)
            if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
                error(f"publication line {line}: invalid publication_url {publication_url}")
        if published_at and not valid_iso_date(published_at):
            error(f"publication line {line}: invalid published_at value {published_at}")
        if state == "PUBLISHED" and not (publication_id or publication_url):
            error(f"publication line {line}: PUBLISHED requires publication_id or publication_url")
        if state == "PUBLISHED" and not published_at:
            error(f"publication line {line}: PUBLISHED requires published_at")

    if errors:
        print("Product integrity validation failed:")
        for item in errors:
            print(f"ERROR: {item}")
        return 1

    for item in warnings:
        print(f"WARNING: {item}")
    print(
        f"Product integrity validation passed: {len(asset_ids)} asset file(s), "
        f"{len(product_ids)} product(s), {len(publication_rows)} publication record(s)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
