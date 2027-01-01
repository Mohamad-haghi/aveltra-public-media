# Public Release Policy

**Authority:** The [AVELTRA Unified Automation Execution Plan](https://github.com/Mohamad-haghi/aveltra-media/blob/main/docs/AVELTRA-AUTOMATION-EXECUTION-PLAN.md) governs the end-to-end lifecycle and approval model. This policy governs only the destination repository's product and release-record requirements.

## Purpose and boundary

This repository is the public library of final AVELTRA media products. It is not a production workspace. Drafts, editable projects, prompts, source files, experiments, internal research, private client material and credentials belong elsewhere.

Only files intended and authorized for public release belong under `01-products/`.

## Product records

Every file under `01-products/` must have exactly one row in `01-products/registry.csv`.

- `product_id` stays stable across versions.
- Each individual file has a unique `asset_id`.
- Files belonging to one product version share the same product ID, version, name, type and release authorization.
- A carousel is one product version with individually registered files and contiguous slide order beginning at 1.
- Do not overwrite a released file in place. Add a new version and preserve the previous record.

## Release authorization

A valid release must be covered by one of these authorization paths:

### A. Existing Instagram Feed single-image standing authorization

For the existing Feed single-image route only, the owner has granted standing permission to transfer an image after reviewing it and uploading that exact image to the private `aveltra-media` inbox. After all automated technical, provenance, rights, privacy and destination checks pass, transfer is permitted without another approval.

Record `standing-owner-authorization-v1` as the registry `approval_ref` and use the dedicated standing-authorized release status. Do not create a fabricated per-image row in `release-approvals.csv`.

### B. Other media families in the unified automated pipeline

For Carousel, Story, Reel, and any other family not covered by the Feed standing authorization:

1. Before the package enters private automation, the owner must explicitly approve the exact immutable package/version and authorize its transfer to this Public Media repository conditional on passing all automated release gates.
2. Capture that authorization evidence at intake, bound to the exact package/version and its hashes or immutable manifest.
3. The automated transfer may create the matching product-specific row in `02-publication-records/release-approvals.csv` from that verified pre-intake authorization evidence.
4. After technical/security/rights/privacy QC passes, the product may be transferred without a second owner approval or post-QC creative/visual gate.
5. Never invent an owner approval, reviewer identity, timestamp, or evidence. If exact-version authorization cannot be verified, fail closed.

This rule implements the no-duplicate-approval lifecycle in the unified plan; it does not lower the required release checks.

## Validator compatibility gate

The validator accepts `visual_qc=PASS` when a human visual review was actually performed. For automated releases with no post-render human visual review, an `APPROVED` row may instead use `visual_qc=NA`, but it must include a non-empty `visual_qc_reason` and a `machine_visual_qc_ref` under `02-publication-records/evidence/visual-qc/`. The referenced JSON receipt must declare schema `1.0`, type `machine_visual_brand_qc`, overall/visual/brand result `PASS`, matching product ID/version/type, a full source commit SHA, a workflow run ID, timestamp, renderer identity, and passing asset-hash, decode, dimensions, brand-policy, layout-bounds and text-overflow checks. Its asset list must exactly match every registry asset for that product/version, including SHA-256 and carousel slide order. The validator checks the receipt path, structure and exact registry hashes. `visual_qc=NA` never means human review passed. Until the producing pipeline emits this receipt and its contract is validated end-to-end, non-Feed automated transfer remains blocked. Never write a fabricated PASS or reviewer.

## C. Historical migrated products

Historical migrated files retain `LEGACY_RELEASED` and the marker `legacy-approved-exports`. This preserves their previous classification and does not claim a new approval.

## Publication records and Metricool boundary

A product being present in this repository does not mean it has been published on a social channel.

- Do not create a Metricool Draft as a required intermediate stage.
- After the owner has inspected the product in Public Media, create a real Metricool queue item only on the owner's explicit instruction.
- New queue items must use `autoPublish=false`; the owner retains control of the final publication.
- Previously owner-authorized scheduled items are historical exceptions and must not be modified or generalized to new products.
- Record actual publications in `02-publication-records/publications.csv` only after provider-confirmed publication, including the exact product version and evidence.

## Repository integrity

The automated validator protects the registry, file paths, IDs, versions, carousel sequence, release references and publication records. It does not assess visual quality, factual accuracy, rights, brand suitability or privacy; the source automation and its release evidence must establish the applicable checks before transfer.

## Working rules

- Governance/code changes use a named branch and pull request.
- Routine automated transfers covered by a valid authorization path do not require a second per-product approval after QC.
- Keep this repository focused on public-ready products and the minimum records/system needed to maintain this boundary.
- Do not add temporary material or internal production assets.
- Do not delete or relocate retained material until its destination and retention decision are confirmed.
