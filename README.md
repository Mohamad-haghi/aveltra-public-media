# AVELTRA Public Media

Public delivery repository for final AVELTRA assets cleared for public exposure and external publishing.

This repository is **not** the production workspace. Do not store drafts, source projects, prompts, private client files, credentials, or unreviewed exports here.

## Repository map

| Path | Responsibility |
|---|---|
| `00-governance/` | Public-media policy and release rules |
| `01-approved-media/` | Final public-approved assets and mandatory registry |
| `02-publishing-support/` | Tested publishing and Metricool procedures |
| `03-test-evidence/` | Sanitized technical fixtures and proof notes only |
| `04-system/` | Automated validation and repository guardrails |
| `.github/workflows/` | Pull-request and main-branch validation |

## Release gate

Every file under `01-approved-media/` must be registered in `01-approved-media/registry.csv` with:
- `status=APPROVED`
- `public_release=true`
- a non-empty `approval_ref`
- a valid `asset_type`

GitHub Actions checks the registry against the actual files. Unregistered, missing, or non-approved assets fail validation.

## Publishing

- [GitHub public Raw URL → Metricool draft route](02-publishing-support/metricool/github-public-media-to-metricool.md)
- [Direct ChatGPT attachment → Metricool draft route](02-publishing-support/metricool/proven-direct-metricool-draft-route.md)

All documented routes stage drafts only. Metricool must use `draft=true` and `autoPublish=false`. A separate explicit human approval is required before public publication.

## Operating rule

Private production workspace → quality review → human approval → registry entry → public approved-media → Metricool draft → separate publication approval.

Read [the public-media policy](00-governance/public-media-policy.md) before adding or moving files.
