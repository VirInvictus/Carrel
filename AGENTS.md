# AGENTS.md (Carrel)

Per-project guidance. This file and `spec.md` are the contract for BOTH this
repo and the companion fork `~/.gitrepos/Carrel-calibre-web`; the fork's own
AGENTS.md covers the code-side hazards.

## What this is

A single-user reading room for Brandon's curated Calibre library
(`~/docs/Calibre Library/`), built on calibre-web. No login, read-only,
Calibre-parity search, wings, a category browser, and a statistics surface,
under an owned Kanagawa Dragon stylesheet.

This repo holds the contract (`spec.md`), the phases (`roadmap.md`), the
release history (`patchnotes.md`), the canonical theme (`theme/`), and the glue
(`justfile`). It holds no application code; the only Python is two stdlib
scripts: `scripts/check-theme.py`, the theme guard that `just check` and CI
both run, and `scripts/lint-selectors.py`, the report-only selector sweep
behind `just lint-selectors`.
All code lives in the fork.

## Hard rules

1. **Never write to `metadata.db`.** Not from code, not from tests, not "just
   to check something". The fork attaches it `mode=ro` (spec §7); keep that
   invariant. Library writes go through the curation workflow
   (`~/docs/Calibre Library/AGENTS.md`), never through this project.
2. **All fork work happens on the `smallscope` branch** (cut from tag
   `0.6.26`). Never commit to `master`; it tracks upstream. Rebases onto new
   upstream tags are deliberate events (spec §3), not routine pulls. Upstream
   0.6.28 moved to Bootstrap 5, so fixes are ported one at a time instead.
3. **The theme's canonical copy is `theme/kanagawa-dragon.css` in THIS repo.**
   The fork's `cps/static/css/` copy is vendored via `just sync-theme`; never
   hand-edit it there.
4. **Palette comes from `~/.gitrepos/kanagawa-dragon-nvim-emacs`.** Don't
   introduce colours outside spec §4.2 (+ §4.3's gold ramp), and don't guess
   hexes. CI enforces this: every colour in the stylesheet, in `logo.svg`,
   and in the fork's `icon.svg` must be one of the hexes pinned in
   `scripts/check-theme.py`, with non-hex notations refused. The logo went
   unguarded until 2026-08-09 and had been carrying a Wave hex the whole
   time; the fork's derivatives went unregenerated until 2026-09-11 and
   kept rendering it.
5. **Tests run against the fixture DB, never the real library.** Read-only
   verification against the real library is fine (spec §10). Anything
   write-capable against `~/docs/Calibre Library/` is forbidden.
6. **Keep the fork diff small and rebase-friendly.** Disable routes rather than
   delete files; isolate new code in new modules.
7. **Dependencies:** cquarry (venv install from PyPI at a pinned version;
   the fork CI pins the matching git tag) is the
   one approved addition. Anything else: stop and ask.
8. **License is GPL-3.0** in both repos.

## Design constraints worth knowing before you touch the theme

- **The sheet is owned, not an override.** caliBlur is not loaded and
  `config_theme` is 0. There is no recolor generator any more; it retired with
  Phase 8, and spec §4.7 records why the override approach failed (rasters are
  unreachable by a colour generator, vendor selectors outrank hand-written
  polish, and a generator that knows one colour notation silently skips the
  others).
- **Figures read as data are mono.** EB Garamond Absinthe has only old-style
  numerals; asking it for lining ones changes nothing (spec §4.4).
- **Check phone width too.** Stock Bootstrap has colours that only appear below
  768px, and a desktop-only check has missed them.
- **Ledgers, not cards.** Shared hairline rules, 3px radius, no drop shadows,
  no hover lift. Covers are presented by alignment and space.
- **Two type registers.** Serif for prose, titles and book metadata; mono for
  every label, count, nav item and table header. That split is what makes the
  chrome read as instrumentation.
- **No categorical colour, anywhere.** Kanagawa fails the categorical checks
  outright (spec §4.3). Magnitude rides the single gold ramp; identity is
  position plus a direct label.
- **Fonts are named for Brandon's machine**, a documented exception to the
  global rule (spec §4.4). `--serif` must lead with `"EB Garamond Absinthe"`:
  plain `"EB Garamond"` resolves to Söhne, a sans. Every stack ends in a
  generic family, which is what makes the phone degrade rather than break.
  CI asserts the lead.
- **Specificity beats source order**, and stock plus Bootstrap both carry
  selectors longer than the obvious override. This has bitten three times; when
  a rule does not apply, check that first.

## Layout and tooling

- `justfile`: bare `just` is inert (it lists recipes; the mutating syncs must
  never run by accident). The recipes: `check` (the theme guard, selftest
  first, then the linter's selftest), `check-theme` (is the fork's vendored copy still the canonical
  one?), `sync-theme` (vendor the CSS into the fork), `sync-logo` (cut the
  fork's icon.svg/icon.png/favicon.ico from logo.svg), `sync` (both syncs
  then both guards; the compound exists because the loose half-run is how
  the stale-artifact month happened), `lint-selectors` (report-only
  selector-vs-DOM sweep; its findings never gate), `serve` (run the fork), `test` (the
  fork's suite).
- Deployment venv `~/.local/share/carrel/venv/` (Python 3.15) holds the dependencies;
  the calibreweb wheel is uninstalled and the fork runs from source, because
  the 0.6.26 tree has no `src/` layout. calibre-web's own `app.db` in
  `~/.calibre-web/` is separate from the library and safe to touch.
- CI runs no application tests (there is no application code). It runs
  `scripts/check-theme.py` (selftest first) and the linter's selftest, the
  same commands as `just check`; the guard's docstring is its authoritative
  description, so this file does not restate it. One boundary worth knowing:
  CI checks the fork out beside this repo (CARREL_FORK) and byte-compares its
  vendored stylesheet and icon.svg, on pull requests too. **Push a theme or
  logo change to the fork first**, or Carrel CI goes red. The rendered
  icon.png/favicon.ico pair needs rsvg-convert/magick and stays a local check
  (CI prints its skip).

## Working notes

- **There is no authentication and the server binds `0.0.0.0`.** The control is
  that it runs only in trusted environments, not the bind address. Read spec
  §11.3 before moving where this runs; that clause has already flipped once.
- Verification gates (spec §10) include checksumming `metadata.db` around a
  browse session and keeping `validate_library.py` at 0 errors. Run them at
  every phase boundary.
- The search bar and wings both depend on cquarry's engine, so consumption is
  genuinely deep now. The library-graduation check-in is boxed in
  `roadmap.md`; revisit if a fourth consumer of library metrics appears.
- The library is in maintenance mode. This project must never create pressure
  to restructure library metadata for the web app's convenience. The web app
  adapts to the library, not the reverse.

## Release flow

Commit and push verified work (the standing push grant in the global file;
force-pushes still need approval), wait for CI to go green, then tag:
annotated `vX.Y.Z` at the release commit, message = that release's
patchnotes entry verbatim (`--cleanup=verbatim`; the full tag procedure
lives in `~/.zcode/AGENTS.md`). This repo's patchnotes headings are
`## N.N.N` without the `v`; the tag carries the `v`, the message stays
verbatim. Version carriers, moved together: `VERSION`, the README's Status
line, the spec's "Last revised" line, and the new `patchnotes.md` heading.
