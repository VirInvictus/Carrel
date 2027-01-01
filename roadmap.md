# Roadmap

What is left for Carrel and its fork, then a short record of what shipped.
Rationale lives in `spec.md`, release detail in `patchnotes.md`, and the fork's
own queue in `Carrel-calibre-web/roadmap.md`. Bugs live in this repo's issue
tracker for both repos.

An unticked box in this file is live work. Finished work is summarized below
without boxes.

## Sign-off: what 1.0.0 waits on

Every phase is code-complete. These four need Brandon's eyes or hands.

- [ ] One browse pass over the whole surface: front page, a wing, a category,
      a detail page, search, and the EPUB reader, at desktop and mobile width
- [ ] Logo verdict. It holds at 64px, works at 32px, and turns to mush at 16px,
      so the favicon wants a simplified variant rather than a resize
- [ ] DNF badge eyeball, whenever a book actually carries the value. One
      deliberate DNF marking in the library unblocks it, and that is a write
      for the curation workflow
- [ ] `VERSION` 1.0.0 once the instance is signed off as daily-driver ready,
      then tag it verbatim

## Later / opportunistic

- [ ] **The remaining ORM reads of library data** (listed in spec §6.3):
      read-only and safe, so they move to cquarry only when they are in the
      way of something
- [ ] **Seal the kobo prefix.** The kobo blueprints register only when Kobo
      sync is on in the config, and it is off. A path seal like the others would
      hold whatever the config says
- [ ] Offer enum read-column support upstream (it is generally useful)
- [ ] Homelab deployment. An always-on host is a different threat model from a
      server run on demand. The auth decision is made (2026-09-11): the
      LAN-trust posture stands and no auth code ships (spec §11.3). Reopen it
      only if the instance leaves the LAN
- [ ] Library-graduation check-in on cquarry. The search bar already depends on
      its engine; revisit if a fourth consumer of library metrics appears (spec
      §12.3, §13.3)

## Standing decisions

Recorded so the next sweep does not raise them again. Reversing one needs a new
recorded decision.

- **No writes, by construction.** No `metadata.db` writes, no reading-status
  writes, no conversion on download, no reading-position write path (spec §1.4,
  §5, §7, §14). In the ecosystem Calibre-parity program these are exclusions
  with reasons, not gaps.
- **Ctrl-K does not index implied category nodes** (2026-08-09). Only leaf tags
  exist as rows, and the parents are one click away in the sidebar tree.
- **The cquarry grids skip upstream's `common_filters`** (2026-09-12, spec §6.3).
- **The OPDS custom-column block and the Calibre-Companion JSON endpoint are
  waived** (2026-09-11). KOReader consumes the feeds as they ship. Revisit only
  if a reader app asks for either.
- **`/basic` keeps its stock skin** (2026-09-14, spec §4.1).
- **`--kngw-black6` is for decoration only** (2026-09-02). Text that carries
  information uses `--kngw-gray3` or brighter.
- **Historical records are corrected with inline dated errata**, never rewritten
  (2026-09-15).
- **The selector linter reports and never gates.** Gating it needs a spec
  amendment and a run of clean reports first.

## Shipped

The full phase logs, with their audit transcripts, are in git:
`git show 0fe42ad:roadmap.md`.

| Phase | What shipped | Release |
| --- | --- | --- |
| 0 | Both repos scaffolded; the fork runs from source | 0.1.0 |
| 1 | Kanagawa Dragon as an override layer over caliBlur | 0.2.0 |
| 2 | Tasks, shelves, e-mail, upload and editing trimmed from the surface | 0.3.0 |
| 3 | `reading_status` badges, read-only; `metadata.db` attached `mode=ro` | 0.4.0 |
| 4 | Wings as browse sections | 0.5.0 |
| 5, 6 | The Kanagawa EPUB reader theme; the fixture-based test suite | 0.6.0 |
| 7, 8 | No login (spec §11); the owned stylesheet and Ctrl-K replace caliBlur (spec §4) | 0.7.0 |
| 9 | Calibre's search grammar and the category browser (spec §13) | 0.8.0 |
| 10 | Statistics (spec §12) | 0.9.0 |
| 11 | Maintenance sweep; the theme guard becomes a script | 0.9.2 |
| 12 | Code sweep and polish; the Currently Reading shelf | 0.9.6 |
| 13 | The sealing release (fork 0.6.40) and the contract catch-up | 0.9.8 |

The fork numbers its own phases: its Phase 7 is the cquarry data layer (spec
§6.3), not the single-user work above.

After Phase 13, the September 2026 audits shipped as 0.9.9 and 0.9.10. The
fork's queue moved to its own roadmap on 2026-09-29. The fork findings once kept
here shipped by fork 0.6.44, apart from the ORM reads and the kobo seal boxed
above.
