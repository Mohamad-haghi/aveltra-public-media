# AVELTRA — GitHub public Raw URL → Metricool draft route

**Status:** End-to-end media transfer and draft creation proven on 2026-12-04.  
**Historical test branch:** `test/metricool-transfer-e2e-2026-12-04`  
**Sanitized fixture retained at:** `90-migration-hold/test-evidence/aveltra-github-bridge-fixture.jpg`

## End-to-end procedure

1. Produce/export an image or video in the private production workspace.
2. Complete human QA and explicit approval for public exposure.
3. Register the exact final file in `01-approved-media/registry.csv`.
4. Read binary bytes and Base64-encode them.
5. Call GitHub `create_blob` with `encoding:"base64"`.
6. Read the current branch head and tree SHA. Add the blob using `create_tree` with the current tree as base.
7. Create a commit and advance only the intended branch with `update_ref`, supplying `expected_sha` to prevent overwriting concurrent changes.
8. Build the public URL:
   `https://raw.githubusercontent.com/Mohamad-haghi/aveltra-public-media/<branch>/<path>`
9. Verify the repository file exists and its blob SHA matches.
10. Put the Raw URL into Metricool `info.media` (not `mediaFiles`). Keep `draft:true` and `autoPublish:false`.
11. Confirm Metricool returns a draft UUID, post ID, provider state and hosted media URL. Reopen Planner and visually inspect the preview before any separate approval.

## Successful E2E proof — 2026-12-04

Fixture: `test-evidence/aveltra-github-bridge-fixture.jpg` on historical test branch. JPEG, 96×96 px, 984 bytes. It is a technical bridge fixture, not campaign creative.

- Git blob SHA: `b7a9ed6ea223510a13e289b55079e7054b2bf440`
- Commit adding fixture: `f778446c012382785f22841d7efaf3165e8a82a4`
- Historical Raw URL:
  `https://raw.githubusercontent.com/Mohamad-haghi/aveltra-public-media/test/metricool-transfer-e2e-2026-12-04/test-evidence/aveltra-github-bridge-fixture.jpg`

Metricool accepted the Raw URL, ingested the media and returned:

| Field | Value |
|---|---|
| Brand / ID | Aveltra / `8511162` |
| Network / type | Instagram / Story |
| Post ID | `453841306` |
| Draft UUID | `-3878165255082064036` |
| Provider state | `PENDING` |
| Draft | `true` |
| Auto publish | `false` |
| Target time | 2026-12-05 13:00 Asia/Tehran |
| Metricool-hosted media | https://static.metricool.com/planner/202612/8511162-file-15337550912649136474.jpeg |
| Planner | https://app.metricool.com/planner/calendar?blogId=8511162&openWithPostUuid=-3878165255082064036 |
| Published publicly | **No — draft only** |

The test branch file was confirmed with the matching Git blob SHA. Metricool's successful response returned a hosted media URL and draft UUID, proving ingestion of the public Raw URL.

## Safety rules

- Only files registered and approved in `01-approved-media/` may be used as production media.
- Keep technical fixtures separate from campaign assets.
- Keep Metricool `draft:true` and `autoPublish:false` during tests and staging.
- No public publication without separate explicit approval.
- Fetch branch head immediately before writing; use guarded ref updates with `expected_sha`.
- Log blob SHA, commit SHA, file path, Raw URL, Metricool ID/UUID and Planner link.

## Known limitations / remaining automation

This proof validates the connector/API transfer chain. It does not prove unattended export from every renderer, full-resolution Reel MP4s, feed carousels, or multi-frame Stories. Those require separate controlled tests. Do not describe the process as fully automated until those tests pass.
