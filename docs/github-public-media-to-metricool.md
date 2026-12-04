# AVELTRA — GitHub public Raw URL → Metricool draft route

**Status:** End-to-end media transfer and draft creation proven on 2026-12-04.  
**Test branch:** `test/metricool-transfer-e2e-2026-12-04`

## End-to-end procedure

1. Produce/export an image or video.
2. Read binary bytes and Base64-encode them.
3. Call GitHub `create_blob` with `encoding:"base64"`.
4. Read current test-branch head and its tree SHA. Add the blob using `create_tree` with the current tree as base.
5. Create a commit and advance only the test branch with `update_ref`, supplying `expected_sha` to prevent overwriting concurrent changes.
6. Build a public URL using:
   `https://raw.githubusercontent.com/Mohamad-haghi/aveltra-public-media/<branch>/<path>`
7. Verify repository file exists on the branch and its blob SHA matches. GitHub connector can fetch binary repository files in Base64 mode.
8. Put the Raw URL into Metricool `info.media` (not `mediaFiles`). Keep `draft:true` and `autoPublish:false`.
9. Confirm Metricool returns a draft UUID, post ID, provider state and its own hosted media URL. Reopen Planner and visually inspect the preview before approving.

## Successful E2E proof — 2026-12-04

Fixture: `test-evidence/aveltra-github-bridge-fixture.jpg` on test branch. JPEG, 96×96 px, 984 bytes. It is only a technical bridge fixture, not a campaign asset.

- Git blob SHA: `b7a9ed6ea223510a13e289b55079e7054b2bf440`
- Commit adding fixture: `f778446c012382785f22841d7efaf3165e8a82a4`
- [Fixture file in GitHub test branch](https://github.com/Mohamad-haghi/aveltra-public-media/blob/test/metricool-transfer-e2e-2026-12-04/test-evidence/aveltra-github-bridge-fixture.jpg)
- Raw URL used:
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

The GitHub file was confirmed by branch `fetch_file` in Base64 mode with the matching blob SHA. The generic GitHub fetch tool does not render binary JPEG as UTF-8; however Metricool's successful response returned a hosted media URL and draft UUID, proving that it accepted and ingested the public Raw URL.

## Safety rules

- Keep tests on the named test branch; do not modify `main` or `business-growth-framework` during experiments.
- Fetch branch head immediately before writing. Use guarded ref updates with `expected_sha`; never force-push blindly.
- Use only approved public assets in the production media directory. Keep test fixtures separate.
- Keep Metricool `draft:true` and `autoPublish:false` during tests. No public publication without separate explicit approval.
- Log every blob SHA, commit SHA, file path, Raw URL, Metricool ID/UUID and Planner link.

## Remaining work

1. Visually reopen the Planner URL and confirm the preview is correct.
2. Repeat using a full-resolution approved image and a production Reel MP4.
3. Automate binary export-to-GitHub upload from the current render workflow, avoiding manual Base64 copy/paste. The present proof validates the connector/API chain, not yet unattended automation from every renderer.
4. Confirm whether the workflow should use a dedicated production branch/folder and retention policy before changing the current publication process.

The direct ChatGPT attachment route is separately documented in [proven-direct-metricool-draft-route.md](proven-direct-metricool-draft-route.md).
