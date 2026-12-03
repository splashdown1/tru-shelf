# Review Notes and Baseline Findings

## Current-state finding

The current Shelf README lists Cloud, Lashing, and Seed under field cards and Forge under Tools, with each marked “On Shelf.” However, inspection of the exact files at Shelf main commit `0d6345f6ee8191b33a11485b91e854d29e41f8d6` found:

- `index.html`: does not yet list Forge, Cloud, Lashing, or Seed.
- `portal/index.html`: does not yet list Forge, Cloud, Lashing, or Seed.
- `tru-door/index.html`: does not yet route to Cloud, Lashing, or Seed.

The README's directory claims therefore exceed the current interactive Shelf, Portal, and Door entries. This proposal addresses that specific discrepancy; it does not treat README presence as proof of working directory or routing integration.

## Evidence capture

- Shelf baseline commit: `0d6345f6ee8191b33a11485b91e854d29e41f8d6`.
- Forge baseline commit: `603c72f6eb9028736b5924ead2374f3cd3a6e3d6`.
- Cloud baseline commit: `9c513f41462a137e60dec0f6db2ff3d1da379715`.
- Lashing baseline commit: `3f8579e4864cbc567c46700f0969e5693db11fca`.
- Seed baseline commit: `a57ace3c70a453ca6dcaf74317d3850062707c08`.
- Door baseline commit: `d1741b8db31c385a91748dbaf8da67dde8671361`.
- Git blob SHAs and SHA-256 values are recorded in `SOURCE-IDENTITY.json`.

## Use of tools/tru_shelf.py

The proposal's `MANIFEST.json` uses the exact five paths in the checked-in `TRACKED_PATHS` list and SHA-256 content hashes, matching the helper's `collect_manifest()` / `sha256_file()` data contract. The GitHub repository connector can create branches and files but cannot execute the repository's Python program in a checkout. Therefore the helper itself has **not** been claimed as executed here. Run its `propose` / `check` commands in a local checkout when performing the implementation workflow. Cross-repository source hashes are supplemental evidence and are not covered by that helper.

## Change boundary

This branch contains proposal documents and baseline evidence only. It does not modify Shelf, Portal, Door, Forge, or any card implementation. It does not create an approval marker. No change has been made to `main`.
