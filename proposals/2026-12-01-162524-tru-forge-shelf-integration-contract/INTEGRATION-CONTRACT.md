# TRU-Forge ↔ TRU-Shelf Integration Contract

**Version:** 0.1  
**Status:** PROPOSED — human review required  
**Scope:** Public discovery and bounded routing of TRU-Forge and three independent field cards  
**Authority:** Human maintainer retains publication and governance authority.

## 1. Purpose

Make TRU-Forge and its three field cards discoverable through the TRU public directory without merging runtimes, storage, credentials, or governance. This is a directory-and-routing integration, not a software fusion.

## 2. Component roles

| Component | Role | Boundary |
|---|---|---|
| TRU-Forge | Local code store and file maker; optional user-directed GitHub push | Tool, not a field lane or autonomous publisher |
| TRU Cloud | Observational cloud classification | No forecasting |
| TRU Lashing | Square, diagonal, shear, and round lashing reference | No load rating or rigging certification |
| TRU Seed | Seed storage and viability reference | No growing advice or germination guarantee |
| TRU-Shelf | Public directory | No central runtime or shared database |
| TRU-Portal | Searchable directory | No answer generation |
| TRU-Door | Routes supported subjects to listed resources | No invented answers; unsupported asks remain GAP |
| TRU-Rules | Lane boundaries | Not silently rewritten by another component |

The cards remain independent repositories and independent offline pages. Forge's local copies do not become the authoritative publication source for the separate card repositories.

## 3. Permitted connections

1. Shelf lists Forge in a clearly separate **Tools** classification.
2. Shelf and Portal list Cloud, Lashing, and Seed as independent **Field Doors**.
3. Door may add narrowly scoped routes to the three cards after the route terms and exclusions are reviewed.
4. Each listing may link to its public page and source repository.
5. Every resource remains independently usable, versioned, and removable from the directory.

Links are references only. They do not authorize execution, mutation, or credential sharing.

## 4. Prohibited connections

The initial integration must not add:

- Runtime fetching or execution of card code by Shelf, Portal, or Door.
- Shared localStorage, memory, user files, or pooled state.
- Shared GitHub tokens or credentials.
- Automatic publishing, merging, or rewriting of repository history.
- Silent substitution when a link, source, or version cannot be verified.
- A dependency on Forge for any card to operate.
- Generated content where the target card has no supported material.

All four pages remain independent. A saved card must continue to function without a network connection.

## 5. Publication and authority

A file created or pushed by Forge is not automatically approved for public listing. Publication requires a deliberate human-controlled repository change. The human reviewer decides whether content, source boundaries, links, and destination are acceptable.

Forge's optional GitHub push remains user-initiated. It grants no publication authority to Shelf, Portal, Door, or an AI system. No credential may appear in a card, catalog entry, manifest, proposal, or exported pack.

## 6. Identity and verification

Every published listing must identify:

- Resource name and classification.
- Repository and file path.
- Public page URL, if available.
- Reviewed repository commit identifier.
- SHA-256 of the reviewed file.
- Git blob SHA for cross-reference.
- Review date and stated scope/exclusions.

A changed file is a new state requiring review. A branch name or live URL alone is not proof that content is unchanged. A missing file, unavailable source, or hash mismatch is **GAP / NOT VERIFIED**; no fallback version is silently accepted.

The existing `tools/tru_shelf.py` manifest covers the five paths in its `TRACKED_PATHS` constant. Cross-repository source hashes are recorded separately in `SOURCE-IDENTITY.json`; the existing helper does not verify those external repositories.

## 7. Failure behavior

- Missing page: show unavailable; do not substitute.
- Missing or changed source: mark not verified.
- Unsupported question: Door returns its existing GAP behavior.
- Offline use: saved cards remain independent.
- Broken directory link: the card itself is not modified to compensate.
- Unreviewed update: retain the last reviewed identity as historical evidence, not as proof that the live page is unchanged.

No component fills a gap by guessing.

## 8. Human approval

This contract is a proposal, not an approval or authorization to implement. Passing checks does not constitute human approval. Each implementation phase must be separately reviewable. The maintainer may approve, revise, reject, or defer any part.

**TRU principle:** Prove what is present. Identify what is missing. Preserve the gap. Let the human decide what changes.
