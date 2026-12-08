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

- `product_id`: stable identifier shared by all files that make up one product.
- `asset_id`: unique identifier for this individual file.
- `product_name`: human-readable product name.
- `product_type`: `image`, `reel`, `story` or `carousel`.
- `version`: product version; released versions are immutable.
- `asset_path`: exact path to the file in this repository.
- `release_status`: `RELEASED` or the migration-only `LEGACY_RELEASED`.
- `approval_ref`: traceable approval record. The legacy marker is permitted only for migrated historical files.
- `source_ref`: provenance or migration reference when known; do not invent one. For legacy files, retain the exact previous path and source commit.
- `created_at` and `updated_at`: ISO date values when known; leave blank when historical dates are unknown.
- `slide_order`: positive integer for carousel slides; blank for other product types.

A carousel is one product with multiple individually registered asset files. Each slide must have a unique order within that product.

## 4. Legacy classification

Assets migrated from the previous `01-approved-media/` collection are recorded as `LEGACY_RELEASED` with the historical approval marker `legacy-approved-exports`. This preserves the former repository's classification without claiming that a new, individually traceable approval record was found.

New releases must use `RELEASED` and a traceable approval reference. The legacy marker must not be reused for new products.

## 5. Versioning and replacement

- Never silently replace a released file at the same path.
- A content change creates a new version and new asset path.
- Keep the prior version registered unless a documented retention decision authorizes removal.
- A product may have several assets; all must share consistent product-level metadata.

## 6. Publication records

Actual channel publications are recorded in `02-publication-records/publications.csv`. A publication record must refer to an existing `product_id`.

A product's presence in the public library does not mean it has been published. Record `PUBLISHED` only after publication is verified. For a published record, include a publication identifier or URL and the publication date/time.

## 7. Blocking controls

Automated validation must block:
- Missing or duplicate asset IDs and paths.
- Unregistered files or registry rows pointing to missing files.
- Unsafe paths, invalid names or unsupported file extensions.
- Unknown product types or release statuses.
- Missing approval references.
- Invalid legacy classification.
- Inconsistent metadata for files grouped under one product.
- Duplicate carousel slide orders or missing slide orders.
- Publication records referencing unknown products or invalid publication states.

Content quality, visual suitability, factual accuracy, brand consistency and permission to publish still require human review. The validator cannot make those judgments.

## 8. Non-blocking observations

The validator may warn about byte-identical files. A warning does not establish that the assets are duplicates in meaning; review before removing either file.

## 9. Security and handling

Never commit credentials, access tokens, private client material or confidential production files. Use the private production workspace for all non-public materials. Public-release approval must be confirmed before a product is added here.

## 10. Change control

Use a named branch, review the diff, pass the automated workflow and merge only after human review. Do not delete or relocate assets without confirming the destination and preserving required records.
