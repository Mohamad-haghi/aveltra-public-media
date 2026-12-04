# AVELTRA — GitHub Public Media to Metricool (E2E test)

Status: **IN PROGRESS — test branch only**  
Branch: `test/metricool-transfer-e2e-2026-12-04`

## Intended route

1. Create/export a final image or video.
2. Encode the binary asset as Base64.
3. Create a Git blob using GitHub `create_blob` with `encoding:"base64"`.
4. Add the blob to a Git tree using `create_tree`, based on the current branch tree.
5. Create a commit and advance only this test branch with a guarded ref update.
6. Build the Raw URL:
   `https://raw.githubusercontent.com/Mohamad-haghi/aveltra-public-media/test/metricool-transfer-e2e-2026-12-04/<path>`
7. Fetch the Raw URL and verify it returns the intended bytes and MIME type.
8. Pass the Raw URL in Metricool `info.media` (not `mediaFiles`) with `draft:true`, `autoPublish:false` and correct provider/network settings.
9. Verify the Metricool draft and its attached media in Planner.

## Test fixture

- File: `test-evidence/aveltra-bridge-test.jpg`
- Original fixture: `aveltra-bridge-test.jpg`
- Purpose: validate binary upload and public Raw URL retrieval; not an approved campaign asset.
- Expected MIME: `image/jpeg`

## Safety and branch rules

- Do not modify `main` or `business-growth-framework` for this test.
- Use only the named test branch.
- Do not publish or automatically schedule public distribution. Metricool payload must use `draft:true` and `autoPublish:false`.
- Verify each stage: blob SHA, commit SHA, branch file fetch, Raw URL fetch, Metricool draft ID/UUID and Planner link.
- If the branch head cannot be safely identified or Raw URL retrieval fails, record the exact blocker; do not force-push blindly.

## Results log

| Stage | Status | Evidence |
|---|---|---|
| Test branch exists | PASS | Branch search returned the named branch |
| Existing branch inspected | PASS | README fetched from test branch |
| Binary blob upload | Pending | — |
| Tree/commit update | Pending | — |
| Raw URL fetch | Pending | — |
| Metricool URL-based draft | Pending | — |
