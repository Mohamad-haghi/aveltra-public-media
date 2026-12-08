# Public Release Policy

## 1. Release boundary

Only final AVELTRA media that is safe for public exposure and explicitly cleared for public release may be stored under `01-products/`.

A file is not approved merely because it was generated, exported, uploaded, placed in a folder, or successfully transferred to a publishing service.

## 2. Required lifecycle

`PRIVATE_PRODUCTION → QUALITY_REVIEW → HUMAN_RELEASE_APPROVAL → PUBLIC_LIBRARY_RELEASE → PUBLISHING_DRAFT → SEPARATE_PUBLICATION_APPROVAL → PUBLICATION_RECORD`

The approval to host a file in this public repository and the approval to publish it on a social channel are two different decisions.

## 3. Product registry

Every file under `01-products/` must have exactly one row in `01-products/registry.csv`.

Required fields:

- `product_id`: stable identifier for the product across its versions.
- `asset_id`: unique identifier for this individual file.
- `product_name`: human-readable product name.
- `product_type`: `image`, `reel`, `story` or `carousel`.
- `version`: version of this product release; all files belonging to one version share this value.
- `asset_path`: exact path to the file in this repository.
- `release_status`: `RELEASED` or the migration-only `LEGACY_RELEASED`.
- `approval_ref`: ID of an `APPROVED` row in `02-publication-records/release-approvals.csv`. The legacy marker is permitted only for migrated historical files.
- `source_ref`: provenance or migration reference when known; do not invent one. For legacy files, retain the exact previous path and source commit.
- `created_at` and `updated_at`: valid ISO date or datetime values when known; leave blank when historical dates are unknown.
- `slide_order`: positive integer for carousel slides; blank for other product types.

A carousel is one product version with multiple individually registered asset files. Its slide order must be unique and contiguous from 1 to the number of slides.

## 4. Legacy classification

Assets migrated from the previous `01-approved-media/` collection are recorded as `LEGACY_RELEASED` with the historical approval marker `legacy-approved-exports`. This preserves the former repository's classification without claiming that a new, individually traceable approval record was found.

New releases must use `RELEASED` and a traceable approval reference. The referenced approval must match the exact `product_id` and `version`, and all mandatory quality gates must pass. The legacy marker must not be reused for new products.

Before release, complete `00-governance/product-acceptance-checklist.md` and create one approval record per product version. Visual, technical, brand and rights checks must be `PASS`; factual and privacy checks may be `NA` only when genuinely not applicable and explained in the notes. Record the reviewer, evidence reference and approval date/time. The validator blocks a `RELEASED` product without a matching approved record.

## 5. Versioning and replacement

- Never silently replace a released file at the same path.
- A content change creates a new version and new asset paths; retain the stable `product_id`.
- Every file within a product version must share the same product name, type, release status and approval reference.
- Keep prior versions registered unless a documented retention decision authorizes removal.

## 6. Publication records

Actual channel publications are recorded in `02-publication-records/publications.csv`. Each record identifies both `product_id` and `product_version`; both must exist in the product registry.

A product's presence in the public library does not mean it has been published. Record `PUBLISHED` only after publication is verified. For a published record, include a publication identifier or valid HTTP(S) URL and the publication date/time.

## 7. Blocking controls

Automated validation must block:
- Missing or duplicate asset IDs and paths.
- Unregistered files or registry rows pointing to missing files.
- Unsafe paths, invalid names or unsupported file extensions.
- Unknown product types or release statuses.
- Missing approval references.
- Invalid legacy classification.
- Inconsistent product identity or release metadata within a product version.
- Duplicate or non-contiguous carousel slide orders.
- Publication records referencing unknown products or versions, invalid identifiers, platforms, URLs or publication states.

Content quality, visual suitability, factual accuracy, brand consistency, licensing, consent and privacy still require human review. The validator checks the presence and consistency of the human decision; it does not inspect the media or independently prove that the decision is correct. The acceptance checklist is the operating guide.

## 8. Non-blocking observations

The validator may warn about byte-identical files. A warning does not establish that the assets are duplicates in meaning; review before removing either file.

## 9. Security and handling

Never commit credentials, access tokens, private client material or confidential production files. Use the private production workspace for all non-public materials. Public-release approval must be confirmed before a product is added here.

## 10. Change control

Use a named branch, review the diff, pass the automated workflow and merge only after human review. Do not delete or relocate assets without confirming the destination and preserving required records.
