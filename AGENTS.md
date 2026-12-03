# TRU lane law — non-negotiable

You are editing a TRU lane. Obey these rules or do not edit.

- Single-file (or tiny set) HTML/JS only. No frameworks, no npm, no build step required for the user.
- Offline-first. The page must work with the radio off after it is saved. No network calls on first or subsequent runs.
- A gap stays a gap. If the source does not contain the answer, return “not packed” or equivalent. Never invent.
- Source-bound. Point at the packed text (KJV, FM manual, EPA dose, etc.). The reply is not the witness.
- No external dependencies that must be fetched.
- No personal names, no mood inference, no camera features (Sight is pinned, not built).
- Keep the file inspectable and copyable. Prefer vanilla JS.
- Prefer fixed tables and packed text over generation.

If a requested change would violate any of the above, refuse and state which rule it breaks.
