# Phase A / B / C Proposal and Verification Plan

**Baseline Shelf commit:** `0d6345f6ee8191b33a11485b91e854d29e41f8d6`  
**Baseline Forge commit:** `603c72f6eb9028736b5924ead2374f3cd3a6e3d6`  
**Baseline Door commit:** `d1741b8db31c385a91748dbaf8da67dde8671361`

## Phase A — Directory alignment

Proposed changes after approval:

1. Keep Forge classified as a **Tool**, not a lane.
2. Add a distinct Tools listing to the Shelf page for Forge:
   - Page: https://splashdown1.github.io/tru-forge/
   - Source: https://github.com/splashdown1/tru-forge
3. Add Cloud, Lashing, and Seed to Shelf as independent Field Doors:
   - Cloud: https://splashdown1.github.io/tru-cloud/ — https://github.com/splashdown1/tru-cloud
   - Lashing: https://splashdown1.github.io/tru-lashing/ — https://github.com/splashdown1/tru-lashing
   - Seed: https://splashdown1.github.io/tru-seed/ — https://github.com/splashdown1/tru-seed
4. Add corresponding entries to Portal's searchable index. Keep Tools distinct from Field Doors; do not make Forge searchable as a field answer.
5. Update descriptive text only where necessary; preserve all unrelated entries and current standalone behavior.

Acceptance checks:

- Shelf shows Forge under Tools and all three cards under Field Doors.
- Portal search finds each card by name and bounded terms.
- Forge is not classified as a field lane.
- Each listing has both page and repository links.

## Phase B — Bounded Door routing

Proposed route families:

| Resource | Positive route terms | Explicit exclusions |
|---|---|---|
| Cloud | cloud type, cloud classification, cirrus, cumulus, stratus, cumulonimbus | forecasts, live weather, storm prediction |
| Lashing | lashing, square lashing, diagonal lashing, shear lashing, round lashing | load ratings, engineered rigging, certification |
| Seed | seed storage, seed viability, seed lifespan, storage conditions | planting instructions, growing advice, guaranteed germination |

Acceptance checks:

- Each supported subject opens only its matching card.
- Unsupported or excluded asks continue to return the existing GAP behavior.
- Door does not fetch, execute, or ingest card content at runtime.
- Forge is not added as an answer route.

## Phase C — Verification and identity

1. Verify the baseline Shelf snapshot against the five-path `tools/tru_shelf.py` tracked manifest in `MANIFEST.json`.
2. Verify each source repository commit and file identity against `SOURCE-IDENTITY.json`.
3. After implementation, capture new SHA-256 and Git blob identities for changed Shelf, Portal, and Door files; record the exact commit IDs.
4. Run `python tools/tru_shelf.py check <proposal-directory>` from a local checkout to verify the Shelf baseline snapshot before applying a proposal. Because implementation necessarily changes tracked files, preserve the baseline check result and create a fresh post-change snapshot for subsequent review rather than weakening the check.
5. Add deterministic regression checks for the Shelf/Portal listings, Door positive routes, and Door GAP exclusions. Record command, result, commit, and hashes.
6. Verify no shared credentials, runtime fetches, external script dependencies, or card-to-Forge dependencies were introduced.

Important scope distinction: the existing helper checks only Shelf's five tracked paths. It does not independently fetch or verify other repositories. The separate source identity manifest covers that additional evidence and must be checked by a distinct hash-verification step.

## Phase gates

- Phase A implementation requires explicit approval of directory placement and descriptions.
- Phase B implementation requires explicit approval of route terms and exclusions.
- Phase C is evidence and verification; a PASS does not approve publication or merge.
