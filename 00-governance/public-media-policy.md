# AVELTRA Public Media Policy

**Repository role:** public delivery endpoint for final, explicitly approved AVELTRA media.  
**This is not** the production workspace, source library, client workspace, or experiment archive.

## 1. Single responsibility

This repository may contain only:
- Final media cleared for public exposure and external publishing.
- Public publishing instructions that contain no secrets or private client information.
- Minimal, non-sensitive technical test evidence.

Production projects, editable/source files, prompts, internal research, drafts, rejected versions, client-private material, credentials, tokens, and unreviewed exports belong in an appropriate private workspace — never here.

## 2. Required lifecycle

Every asset follows this sequence:

`INCOMING (private) → QA → HUMAN_APPROVED → PUBLIC_RELEASE → PUBLISHING_DRAFT → separately approved publication`

A file is not approved merely because it was generated, uploaded, placed in a folder, or successfully transferred to Metricool.

Only assets with a registry entry in `01-approved-media/registry.csv`, `status=APPROVED`, `public_release=true`, and a recorded approval reference may live under `01-approved-media/`.

Existing files previously held in the main branch's `approved-exports/` directory are carried forward as legacy-approved assets. This is a migration classification, not blanket approval for future files.

## 3. Required registry fields

- `path`: exact repository path, unique.
- `status`: currently only `APPROVED` is eligible for the public-media directory.
- `public_release`: must be `true`.
- `approval_ref`: traceable approval record or the explicit legacy marker used for migrated assets.
- `asset_type`: `image`, `video`, or `campaign`.

Any asset missing a valid registry entry fails validation.

## 4. Naming and organization

- Use lowercase ASCII, numbers, hyphens, underscores, and file extensions.
- Use descriptive, stable names; avoid `final-final`, `new`, `latest`, `copy`, and unexplained version suffixes.
- Approved media belongs under `01-approved-media/images/`, `videos/`, or `campaigns/`.
- Publishing instructions belong under `02-publishing-support/`.
- Sanitized technical fixtures belong under `03-test-evidence/`.
- Governance belongs under `00-governance/`; validators and automation belong under `04-system/`.

## 5. Publishing safety

- Metricool staging must explicitly use `draft=true` and `autoPublish=false`.
- A draft or successful media ingestion is not publication approval.
- Human approval to publish is a separate action from approval to expose an asset in this public repository.
- Never store access tokens, API keys, passwords, private URLs, or personal/client-sensitive data.
- Re-fetch brand settings and timezone before a real publishing operation.
- Keep production and test identities clearly separated.

## 6. Change control

- Work on a named branch; do not experiment directly on `main`.
- Every change must have a clear purpose and a reviewable diff.
- CI validation must pass before merge.
- Move or delete an asset only after confirming its destination and preserving required evidence.
- Do not create a new folder, duplicate file, branch, or policy unless it has a defined role.
- Retire obsolete branches after confirming their unique contents have been safely handled.

## 7. Definition of done

A repository change is complete only when:
1. The file is in its one authoritative location.
2. Its status and approval are traceable.
3. Automated validation passes.
4. Publishing instructions match the tested workflow.
5. No draft, source, private, or unreviewed material has entered the approved-media area.
6. README and links reflect the actual structure.
