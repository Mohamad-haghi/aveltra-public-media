"""Regression tests for the public-media product validator."""
import csv
import hashlib
import io
import json
import importlib.util
import tempfile
import unittest
from pathlib import Path
from contextlib import redirect_stdout
from types import SimpleNamespace
from unittest.mock import patch

MODULE_PATH = Path(__file__).resolve().parents[1] / "validate_products.py"
SPEC = importlib.util.spec_from_file_location("validate_products", MODULE_PATH)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.products = self.root / "01-products"
        self.products.mkdir()
        (self.root / "02-publication-records").mkdir()
        self.registry = self.products / "registry.csv"
        self.publications = self.root / "02-publication-records" / "publications.csv"
        self.approvals = self.root / "02-publication-records" / "release-approvals.csv"
        self.product_fields = [
            "product_id", "asset_id", "product_name", "product_type", "version",
            "asset_path", "release_status", "approval_ref", "source_ref",
            "created_at", "updated_at", "slide_order",
        ]
        self.approval_fields = [
            "approval_id", "product_id", "product_version", "reviewer", "decision",
            "visual_qc", "visual_qc_reason", "machine_visual_qc_ref", "technical_qc",
            "factual_qc", "brand_qc", "rights_qc", "privacy_qc", "evidence_ref",
            "approved_at", "authorization_policy_id", "notes",
        ]
        self.publication_fields = [
            "publication_record_id", "product_id", "product_version", "platform",
            "publication_id", "publication_url", "published_at", "publication_status", "notes",
        ]
        self.write_rows(self.registry, self.product_fields, [{
            "product_id": "sample-carousel",
            "asset_id": "asset-0001",
            "product_name": "Sample carousel",
            "product_type": "carousel",
            "version": "1.0",
            "asset_path": "01-products/carousels/sample/01-cover.png",
            "release_status": "RELEASED",
            "approval_ref": "approval-123",
            "source_ref": "",
            "created_at": "2026-12-01",
            "updated_at": "",
            "slide_order": "1",
        }])
        (self.products / "carousels" / "sample").mkdir(parents=True)
        (self.products / "carousels" / "sample" / "01-cover.png").write_bytes(b"test-image")
        self.write_rows(self.publications, self.publication_fields, [])
        self.write_rows(self.approvals, self.approval_fields, [{
            "approval_id": "approval-123", "product_id": "sample-carousel",
            "product_version": "1.0", "reviewer": "reviewer-1", "decision": "APPROVED",
            "visual_qc": "PASS", "visual_qc_reason": "", "machine_visual_qc_ref": "",
            "technical_qc": "PASS", "factual_qc": "NA",
            "brand_qc": "PASS", "rights_qc": "PASS", "privacy_qc": "NA",
            "evidence_ref": "review-notes-001", "approved_at": "2026-12-01T10:00:00Z",
            "notes": "No factual claims; no people or personal data.",
        }])
        self.patches = [
            patch.object(validator, "ROOT", self.root),
            patch.object(validator, "PRODUCT_ROOT", self.products),
            patch.object(validator, "REGISTRY", self.registry),
            patch.object(validator, "PUBLICATIONS", self.publications),
            patch.object(validator, "APPROVALS", self.approvals),
        ]
        for item in self.patches:
            item.start()

    def tearDown(self):
        for item in reversed(self.patches):
            item.stop()
        self.temp.cleanup()

    @staticmethod
    def write_rows(path, fields, rows):
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def run_validator(self):
        output = io.StringIO()
        with redirect_stdout(output):
            returncode = validator.main()
        return SimpleNamespace(returncode=returncode, stdout=output.getvalue())

    def registry_rows(self):
        with self.registry.open(newline="", encoding="utf-8") as handle:
            return list(csv.DictReader(handle))

    def test_valid_single_slide_carousel_passes(self):
        self.assertEqual(validator.main(), 0)

    def test_carousel_slide_sequence_must_be_contiguous(self):
        rows = self.registry_rows()
        second = dict(rows[0], asset_id="asset-0002", asset_path="01-products/carousels/sample/03-last.png", slide_order="3")
        rows.append(second)
        (self.products / "carousels" / "sample" / "03-last.png").write_bytes(b"second-image")
        self.write_rows(self.registry, self.product_fields, rows)
        self.assertEqual(validator.main(), 1)

    def test_publication_must_reference_existing_product_version(self):
        publication = {
            "publication_record_id": "pub-0001",
            "product_id": "sample-carousel",
            "product_version": "2.0",
            "platform": "instagram",
            "publication_id": "ig-123",
            "publication_url": "https://instagram.com/p/example",
            "published_at": "2026-12-02T10:00:00Z",
            "publication_status": "PUBLISHED",
            "notes": "",
        }
        self.write_rows(self.publications, self.publication_fields, [publication])
        self.assertEqual(validator.main(), 1)


    def test_released_product_without_approval_record_fails(self):
        self.write_rows(self.approvals, self.approval_fields, [])
        self.assertEqual(validator.main(), 1)

    def test_standing_authorized_instagram_image_passes_without_per_asset_approval(self):
        rows = self.registry_rows()
        old_path = self.products / "carousels" / "sample" / "01-cover.png"
        old_path.unlink()
        (self.products / "images" / "instagram").mkdir(parents=True)
        (self.products / "images" / "instagram" / "sample-feed.png").write_bytes(b"feed-image")
        rows[0].update({
            "product_type": "image",
            "asset_path": "01-products/images/instagram/sample-feed.png",
            "release_status": "STANDING_AUTHORIZED_RELEASE",
            "approval_ref": validator.STANDING_AUTHORIZATION,
            "source_ref": "aveltra-media:review-run/image.png@aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa#sha256:" + ("b" * 64),
            "slide_order": "",
        })
        self.write_rows(self.registry, self.product_fields, rows)
        self.write_rows(self.approvals, self.approval_fields, [])
        self.assertEqual(validator.main(), 0)

    def test_standing_authorization_is_restricted_to_instagram_images(self):
        rows = self.registry_rows()
        rows[0].update({
            "release_status": "STANDING_AUTHORIZED_RELEASE",
            "approval_ref": validator.STANDING_AUTHORIZATION,
        })
        self.write_rows(self.registry, self.product_fields, rows)
        self.assertEqual(validator.main(), 1)

    def test_standing_authorization_requires_exact_policy_marker(self):
        rows = self.registry_rows()
        old_path = self.products / "carousels" / "sample" / "01-cover.png"
        old_path.unlink()
        (self.products / "images" / "instagram").mkdir(parents=True)
        (self.products / "images" / "instagram" / "sample-feed.png").write_bytes(b"feed-image")
        rows[0].update({
            "product_type": "image",
            "asset_path": "01-products/images/instagram/sample-feed.png",
            "release_status": "STANDING_AUTHORIZED_RELEASE",
            "approval_ref": "not-the-standing-policy",
            "source_ref": "aveltra-media:review-run/image.png@aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa#sha256:" + ("b" * 64),
            "slide_order": "",
        })
        self.write_rows(self.registry, self.product_fields, rows)
        self.write_rows(self.approvals, self.approval_fields, [])
        self.assertEqual(validator.main(), 1)

    def test_approval_with_failed_rights_check_cannot_be_approved(self):
        with self.approvals.open(newline="", encoding="utf-8") as handle:
            approvals = list(csv.DictReader(handle))
        approvals[0]["rights_qc"] = "FAIL"
        self.write_rows(self.approvals, self.approval_fields, approvals)
        self.assertEqual(validator.main(), 1)

    def test_not_applicable_check_requires_reason(self):
        with self.approvals.open(newline="", encoding="utf-8") as handle:
            approvals = list(csv.DictReader(handle))
        approvals[0]["notes"] = ""
        self.write_rows(self.approvals, self.approval_fields, approvals)
        self.assertEqual(validator.main(), 1)


    def write_machine_visual_receipt(self, *, reason="No post-render human visual review; machine visual/brand QC receipt is authoritative.", receipt_overrides=None, asset_hash_override=None, receipt_ref="02-publication-records/evidence/visual-qc/sample.json"):
        with self.approvals.open(newline="", encoding="utf-8") as handle:
            approvals = list(csv.DictReader(handle))
        approvals[0]["visual_qc"] = "NA"
        approvals[0]["visual_qc_reason"] = reason
        approvals[0]["machine_visual_qc_ref"] = receipt_ref
        self.write_rows(self.approvals, self.approval_fields, approvals)

        registry = self.registry_rows()[0]
        asset = self.root / registry["asset_path"]
        digest = hashlib.sha256(asset.read_bytes()).hexdigest()
        receipt = {
            "schema_version": "1.0",
            "receipt_type": "machine_visual_brand_qc",
            "result": "PASS",
            "visual_qc": "PASS",
            "brand_qc": "PASS",
            "product_id": registry["product_id"],
            "product_version": registry["version"],
            "product_type": registry["product_type"],
            "renderer": "aveltra-media/test-renderer@0123456789abcdef",
            "source_commit": "0123456789abcdef0123456789abcdef01234567",
            "workflow_run_id": "123456789",
            "created_at": "2027-01-01T08:00:00Z",
            "rights_evidence_ref": "https://example.invalid/rights-evidence",
            "checks": {
                "asset_hashes": "PASS",
                "media_decode": "PASS",
                "dimensions": "PASS",
                "brand_policy": "PASS",
                "layout_bounds": "PASS",
                "text_overflow": "PASS",
                "technical_qc": "PASS",
                "rights_clearance": "PASS",
            },
            "assets": [{
                "asset_id": registry["asset_id"],
                "asset_path": registry["asset_path"],
                "sha256": asset_hash_override or digest,
                "slide_order": 1,
            }],
        }
        if receipt_overrides:
            receipt.update(receipt_overrides)
        receipt_path = self.root / receipt_ref
        receipt_path.parent.mkdir(parents=True, exist_ok=True)
        receipt_path.write_text(json.dumps(receipt), encoding="utf-8")

    def test_approved_visual_na_requires_reason_and_receipt(self):
        self.write_machine_visual_receipt(reason="")
        (self.root / "02-publication-records/evidence/visual-qc/sample.json").unlink()
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("visual_qc=NA requires an explicit visual_qc_reason", result.stdout)
        self.assertIn("machine visual/brand QC receipt is missing", result.stdout)

    def test_approved_visual_na_with_matching_machine_receipt_passes(self):
        self.write_machine_visual_receipt()
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_machine_visual_receipt_must_match_asset_hashes(self):
        self.write_machine_visual_receipt(asset_hash_override="0" * 64)
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("asset manifest does not match registry hashes", result.stdout)

    def test_machine_visual_receipt_product_identity_must_match(self):
        self.write_machine_visual_receipt(receipt_overrides={"product_id": "other-product"})
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("receipt product_id does not match approval", result.stdout)

    def test_machine_visual_receipt_path_is_confined_to_evidence_directory(self):
        self.write_machine_visual_receipt(
            receipt_ref="02-publication-records/evidence/visual-qc/../outside.json"
        )
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unsafe or out-of-scope machine_visual_qc_ref", result.stdout)

    def test_duplicate_approval_for_same_product_version_fails(self):
        with self.approvals.open(newline="", encoding="utf-8") as handle:
            approvals = list(csv.DictReader(handle))
        duplicate = dict(approvals[0], approval_id="approval-456")
        self.write_rows(self.approvals, self.approval_fields, approvals + [duplicate])
        self.assertEqual(validator.main(), 1)

    def test_approved_record_requires_reviewer_and_evidence(self):
        with self.approvals.open(newline="", encoding="utf-8") as handle:
            approvals = list(csv.DictReader(handle))
        approvals[0]["reviewer"] = ""
        approvals[0]["evidence_ref"] = ""
        self.write_rows(self.approvals, self.approval_fields, approvals)
        self.assertEqual(validator.main(), 1)

    def test_automation_authorized_non_feed_release_passes_without_owner_gate(self):
        rows = self.registry_rows()
        rows[0].update({
            "release_status": "AUTOMATION_AUTHORIZED_RELEASE",
            "approval_ref": "automation-sample-carousel-v1-0",
            "source_ref": "aveltra-media:release-tag/01-cover.png@" + ("a" * 40) + "#sha256:" + ("b" * 64),
        })
        self.write_rows(self.registry, self.product_fields, rows)
        approvals = [{
            "approval_id": "automation-sample-carousel-v1-0",
            "product_id": "sample-carousel", "product_version": "1.0",
            "reviewer": "AVELTRA_AUTOMATION", "decision": "AUTOMATED_RELEASE",
            "visual_qc": "NA", "visual_qc_reason": "No human visual gate; machine receipt attached.",
            "machine_visual_qc_ref": "02-publication-records/evidence/visual-qc/sample.json",
            "authorization_policy_id": validator.AUTOMATION_AUTHORIZATION,
            "technical_qc": "PASS", "factual_qc": "NA", "brand_qc": "PASS",
            "rights_qc": "PASS", "privacy_qc": "NA",
            "evidence_ref": "https://github.com/Mohamad-haghi/aveltra-media/blob/" + ("a" * 40) + "/docs/AVELTRA-AUTOMATION-TRANSFER-POLICY.md",
            "approved_at": "2027-01-01T08:00:00Z",
            "notes": "Standing automation policy; no per-product owner approval. factual_qc NA: no claims. privacy_qc NA: no personal data.",
        }]
        self.write_rows(self.approvals, self.approval_fields, approvals)
        self.write_machine_visual_receipt()
        result = self.run_validator()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_automation_release_rejects_human_reviewer_identity(self):
        rows = self.registry_rows()
        rows[0].update({
            "release_status": "AUTOMATION_AUTHORIZED_RELEASE",
            "approval_ref": "automation-sample-carousel-v1-0",
            "source_ref": "aveltra-media:release-tag/01-cover.png@" + ("a" * 40) + "#sha256:" + ("b" * 64),
        })
        self.write_rows(self.registry, self.product_fields, rows)
        self.write_rows(self.approvals, self.approval_fields, [{
            "approval_id": "automation-sample-carousel-v1-0",
            "product_id": "sample-carousel", "product_version": "1.0",
            "reviewer": "human-owner", "decision": "AUTOMATED_RELEASE",
            "visual_qc": "NA", "visual_qc_reason": "machine only",
            "machine_visual_qc_ref": "02-publication-records/evidence/visual-qc/sample.json",
            "authorization_policy_id": validator.AUTOMATION_AUTHORIZATION,
            "technical_qc": "PASS", "factual_qc": "NA", "brand_qc": "PASS",
            "rights_qc": "PASS", "privacy_qc": "NA",
            "evidence_ref": "https://github.com/Mohamad-haghi/aveltra-media/blob/" + ("a" * 40) + "/docs/AVELTRA-AUTOMATION-TRANSFER-POLICY.md",
            "approved_at": "2027-01-01T08:00:00Z", "notes": "justification",
        }])
        result = self.run_validator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("reviewer must be AVELTRA_AUTOMATION", result.stdout)

    def test_impossible_calendar_date_fails(self):
        rows = self.registry_rows()
        rows[0]["created_at"] = "2026-02-31"
        self.write_rows(self.registry, self.product_fields, rows)
        self.assertEqual(validator.main(), 1)


if __name__ == "__main__":
    unittest.main()
