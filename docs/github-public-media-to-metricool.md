# AVELTRA — GitHub Public Media to Metricool (E2E test)

Status: **END-TO-END TRANSFER PROVEN — 2026-12-04**  
Branch: `test/metricool-transfer-e2e-2026-12-04`

## Proven route

1. Create/export a media file.
2. Encode the binary bytes as Base64.
3. Create a Git blob with GitHub `create_blob`, encoding `base64`.
4. Add the blob to a tree with `create_tree`, based on the current branch tree.
5. Create a commit and advance only this test branch using `update_ref` with `expected_sha` (guarded update).
6. Construct the Raw URL:
   `https://raw.githubusercontent.com/Mohamad-haghi/aveltra-public-media/test/metricool-transfer-e2e-2026-12-04/test-evidence/aveltra-github-bridge-fixture.jpg`
7. Confirm the repository file exists on the test branch and fetches as Base64 using GitHub `fetch_file`.
8. Pass the Raw URL in Metricool `info.media` (not `mediaFiles`) with `draft:true`, `autoPublish:false`, the correct provider and content type.
9. Confirm Metricool accepts and ingests the media; record the returned Metricool-hosted media URL and Planner draft URL.

## Binary test fixture

- Repository path: `test-evidence/aveltra-github-bridge-fixture.jpg`
- Type: JPEG, 96 × 96 pixels, 984 bytes.
- Purpose: small technical fixture for proving the binary bridge; **not** a campaign-ready or approved creative.
- Blob SHA: `b7a9ed6ea223510a13e289b55079e7054b2bf440`
- File fetch SHA: `b7a9ed6ea223510a13e289b55079e7054b2bf440`
- Branch commit containing the file: `f778446c012382785f22841d7efaf3165e8a82a4`
- GitHub file page: https://github.com/Mohamad-haghi/aveltra-public-media/blob/test/metricool-transfer-e2e-2026-12-04/test-evidence/aveltra-github-bridge-fixture.jpg

## Metricool E2E proof — 2026-12-04

A draft was successfully created using the GitHub Raw URL in `media`.

| Field | Verified value |
|---|---|
| Operation | Metricool `createScheduledPost` |
| Brand | Aveltra |
| Brand ID | `8511162` |
| Network / type | Instagram / Story |
| Input method | Public GitHub Raw URL in `info.media` |
| Metricool post ID | `453841306` |
| Draft UUID | `-3878165255082064036` |
| Returned provider state | `PENDING` |
| Draft | `true` |
| Auto publish | `false` |
| Target time | 2026-12-05 13:00 |
| Timezone | `Asia/Tehran` |
| Metricool-hosted media URL | `https://static.metricool.com/planner/202612/8511162-file-15337550912649136474.jpeg` |
| Planner URL | https://app.metricool.com/planner/calendar?blogId=8511162&openWithPostUuid=-3878165255082064036 |
| Publicly published | **No — draft only** |

Metricool's successful response returned a hosted media URL and a draft UUID, proving that it accepted the Raw URL and ingested the media into its own planner storage. The GitHub connector's generic raw fetch could not display binary JPEG content as UTF-8; that limitation does not negate the successful Metricool ingestion. The file itself was independently confirmed on the branch by `fetch_file` in Base64 mode with matching blob SHA.

## What remains to be verified

- Reopen the Planner URL in the connected Metricool account and visually inspect the preview. The API response proves ingestion/draft creation, but this step is the final visual QA.
- Repeat with a production-resolution approved image and a real Reel MP4. The current proof is a tiny JPEG Story fixture only.
- Determine whether production assets can be pushed into the public repo automatically from the existing render workflow without a manual Base64 bridge. That is a separate automation task.

## Safety and branch rules

- Do not modify `main` or `business-growth-framework` for this experiment.
- Keep this experiment isolated on `test/metricool-transfer-e2e-2026-12-04`.
- Do not publish or automatically schedule public distribution. Use `draft:true` and `autoPublish:false`.
- For each new test, record blob SHA, commit SHA, file-fetch result, Metricool ID/UUID and Planner link.
- Do not force-update the branch blindly; fetch its current head and use an expected SHA.

## Relation to the other proven route

The ChatGPT attachment-based Metricool route is separately documented in `docs/proven-direct-metricool-draft-route.md`. This document describes the alternate public-URL route. Both currently produce review-only drafts; neither authorizes public posting.
