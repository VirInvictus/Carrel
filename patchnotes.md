# Patchnotes
## 0.9.15 (2027-01-01): Bring the docs up to date with the library and upstream

Documentation only. Ships with fork 0.6.59, which carries the other half.

- **The spec says how upstream is followed.** The base stays at calibre-web
  0.6.26 and fixes are ported by hand, because 0.6.28 moved to Bootstrap 5 and
  this stylesheet is written for Bootstrap 3. It is reviewed through 0.6.28.
- **Stale figures corrected.** The library has 12,329 books and 34 wings, not
  7,200 and 31. The search counts from July keep their date, with today's beside
  them.
- **Stale claims corrected.** cquarry now evaluates the LCC column itself, and the
  library's rules live in its `AGENTS.md`.
- **Two lessons written down:** figures read as data are mono, and colour checks
  need a phone width as well as a desktop one.
- **The README describes the new statistics page,** and its screenshots are new.

## 0.9.14 (2027-01-01): Style the new statistics page and the error page

Ships with fork 0.6.58, which vendors this stylesheet and rebuilds
`/statistics`.

- **Styles for the new statistics page.** Heat grids for the calendar, the hours
  and the genres, a column for every publication year, paired ledgers, and a
  reading line above each chart. Everything stays on the gold ramp.
- **The error page is themed (#33).** A mistyped or sealed address showed a light
  grey page with teal links.
- **Statistics figures line up.** 0.9.13 said they did, and they did not: EB
  Garamond Absinthe has no lining numerals to switch to. Headline figures are
  now mono, like every other count.
- **Two stock colours at phone width.** The search box had white lines above and
  below it, and the current menu item was light grey.
- **The spec describes what ships.** Section 12 is rewritten around the new page,
  including its rules on local time and linked rows, and the cquarry floor is
  3.22.0 (#34).

Checked in Chrome at desktop and phone width with hover, focus, pressed and
disabled states forced: no colour outside the palette.

## 0.9.13 (2027-01-01): Keep stock Bootstrap colours and low-contrast text off the page

Ships with fork 0.6.56, which vendors this stylesheet.

- **Stock colours no longer show through (#23).** Bootstrap's longer selectors
  were beating the sheet. Pagination flashed light grey and blue on hover, the
  admin panels were light grey under light text, disabled inputs were near
  white, and pressed or disabled buttons went grey, cyan or blue. Each now has a
  rule of matching length in Dragon colours.
- **The same fault in places the issue did not list.** Table rules, count
  badges, dialog headers and close buttons, the admin headings, the series line
  under a cover, and a few hairlines were also stock colours.
- **Detail-page values are as readable as their labels (#24).** The series
  count, page count, reading progress, highlight count and Archive label move
  from 2.92:1 to 4.82:1 contrast. The series position, such as `#1`, now takes
  the grey it was always meant to have.
- **The guard checks contrast (#31).** Six pairs of text and background colour
  must reach 4.5:1, computed from the hexes in `:root`. Statistics figures use
  tabular numerals, so they line up.
- **The spec records the fork's 0.6.55 contract (#11).** Custom columns on the
  book page come from cquarry, the reader checks a device position before
  opening at it, and the cquarry floor is 3.21.1.

Checked in Chrome on 16 live pages, with hover, focus, pressed and disabled
states forced: no colour outside the palette. The 404 page is not covered. It
does not load this stylesheet.

## 0.9.12 (2027-01-01): Close the theme guard's bypasses and check vendored CSS in CI

Guard and linter only. The stylesheet is unchanged.

- **CI compares the fork's stylesheet with the canonical one (#25).** It already
  checked out the fork to compare the icon, but never the CSS, so a forgotten
  `just sync-theme` passed. Both comparisons fail on pushes and pull requests
  alike. A theme change is pushed to the fork first.
- **Bypasses closed (#22).** The guard now refuses `var( --missing )` and
  `VAR(--missing)`, a later `--serif` or `--mono` override, a raw hex in a rule
  nested inside `:root`, and caliBlur in any letter case. A `CARREL_FORK` that
  does not exist fails instead of skipping the fork checks. A missing `:root` is
  no longer reported as an unclosed one, and `#dec-row` is no longer read as the
  colour `#dec`.
- **Failures name their lines (#26).** Each problem that has a place in the file
  reports it, counted in the original file with its comments.
- **The selftest runs the real pipeline (#32).** The checks are now
  `check_sheet()`, `check_logo()` and `check_fork()`, which take what they check
  as arguments. The selftest breaks a good sheet one way at a time and runs it
  through the same functions as a real run: 58 checks, where 24 used to call
  isolated helpers. Undoing each fix in turn turns it red.
- **The selector linter works in both directions (#21).** Its template-to-sheet
  half could never report anything, because it looked each class up in a word
  list built from the same templates. It also honours `CARREL_FORK`, prints one
  note instead of 93 false reports when there is no fork, and tells ids from
  classes. Its findings still never gate; its own selftest does.

## 0.9.11 (2027-01-01): Reconcile the contract docs and the release record

Documentation only. The theme, the guard and the fork are unchanged.

- **The spec agrees with itself about regex screening (#27).** Section 13.2
  still said saved-search and wing bodies reached from the search bar were
  unscreened, while 8.2 said the opposite. The bar screens them as they are
  expanded, since cquarry 2.19.2. Only the sidebar's own evaluation is
  unscreened, and both sections now say so.
- **The spec's list of remaining ORM reads is accurate (#27).** The audio
  branch of `read_book` left it in fork 0.6.42. The entity overview pages, the
  typeahead endpoints, the detail page's custom-column lookup and four OPDS
  reads were missing from it and are now listed.
- **The roadmap shows live work first (#30).** It opens with the four sign-off
  items that 1.0.0 waits on and the opportunistic list, then the standing
  decisions, then one table of shipped phases. The fifth sign-off item, syncing
  the `cps` alias to the dotfiles repo, turned out to be done. The full logs
  stay readable with `git show 0fe42ad:roadmap.md`. `project.done` is gone: it
  repeated the sign-off list with an old count.
- **The agent guide and README match the repo (#29).** `AGENTS.md` names both
  scripts and the real version carriers. The README lists `just sync` and
  `just lint-selectors`, and states the network-exposure warning once. Its
  second warning called the bind address the control, which spec 11.3 denies.
- **GitHub shows the right latest release (#28).** The backfilled v0.9.0 had
  taken the Latest marker from v0.9.10, and ten backfilled titles began with a
  raw `## `.

Also recorded here, because it landed after 0.9.10 without an entry (#28):

- **Contract.** Derived views serve the last good value while they rebuild in
  the background (spec 6.3 and 8.2, 2026-11-04). The cquarry floor rose to
  1.31.0, 2.18.0 and then 2.19.2, installed from PyPI. Spec 13.2 gained the
  search bar's regex screen (2026-12-20).
- **Repository.** `CLAUDE.md` became `AGENTS.md`, with a release-flow section.
  The fork's queue moved to the fork's roadmap, and bugs for both repos moved to
  this issue tracker. The README gained its status line, the deployment warning
  and a link to the software catalogue.
- **CI.** The workflow pins its actions by commit, runs with read-only
  permissions and a timeout, and cancels superseded runs. Dependabot groups the
  action updates. `FUNDING.yml` was added.

## 0.9.10 (2026-09-15)

### The final-blitz release: the audit lane executed, the guard hardened, the contract synced

The 2026-09-13 final audit's ranked list, worked top-down in one release.
Fork-side touches are logged under the cross-repo grant (#117): the series
double-render fix and the read-guard cleanup (e7949b95, cec662ab), plus the
vendored theme (ac000655). Fork suite 86 green throughout.

- **The decorator counts are restated as wording (the HIGH).** The
  correction-of-the-correction: the figures were family counts of
  `@login_required_if_no_ano` all along (39 across 5 modules at the 0.6.26
  base; 37 still upstream-side plus the fork's own 5 at HEAD, 42 across 10),
  and no doc said which spelling it meant. Spec 11.1/11.2 now name it and
  note admin.py's 94 route protections ride upstream's wrapper decorators;
  the 0.9.9 entry carries a dated erratum; README says the same in one
  breath.
- **The dropdown menu is themed.** The Bootstrap `.dropdown-menu` on the
  detail page (multi-format Download, Read/Listen in Browser) was the last
  stock-white surface; one rule block (black2 ground, hairline border, gray
  mono items, orange hover) in the canonical sheet, vendored by
  `just sync-theme`, verified against the real bootstrap cascade on a
  scratch page. Latent on the live instance until a 2+-format book exists
  (today's library has none); recorded so nobody expects to see it tomorrow.
- **The cover read tick keeps its icon font.** `.badge.glyphicon` re-pins
  Glyphicons Halflings past the mono badge rules (0-2-0 had beaten 0-1-0);
  the \e013 checkmark no longer depends on an installed Nerd Font.
  Computed style verified on the live app.
- **check-theme is hardened, and guards itself.** The full 148-name colour
  list (whitesmoke no longer sails through), the modern notation set
  refused (oklch/lab/lch/hwb/color/color-mix/light-dark/device-cmyk), raw
  hex outside :root fails outright (the old check subtracted root_hexes, so
  a declared mid-file hex passed), `--mono` pinned symmetrically with
  `--serif`, brace-aware :root extraction, var() resolution, and the
  fork's icon.png/favicon.ico re-rendered and byte-compared when
  rsvg-convert and magick exist (render determinism verified; graceful
  skip on CI, whose actions also bump to checkout/setup-python v7 and run
  the new `--selftest`: 24 reintroduced bypass classes, each refused).
  Verified the old way too: every bypass class reintroduced into the real
  sheet failed the run. The CI gate now checks the fork out beside this
  repo (the 2026-09-15 answer to the coupling question), so the icon
  byte-diff runs on CI and Carrel CI reddens on fork icon drift by
  design; the rendered pair stays local.
- **The GitHub presentation batch is executed.** Releases for v0.9.7,
  v0.9.8 and v0.9.9 are cut from their tags, verbatim bodies
  (`--notes-from-tag`); the v0.9.7 body publishes its recorded em-dash
  as-is, the 2026-09-15 answer to the force-push question (the tag is the
  immutable record; nothing forward-facing carries the character). The
  README gains a Screenshots section hotlinking the fork's six images from
  `smallscope` (the coupling is stated right under the heading), the repo
  description now names Carrel-calibre-web, the topics swap landed (docs,
  just and gpl-30 out; design-system, typography and reading-room in), and
  the never-initialized wiki is off.
- **The ledger grows its missing rows.** `.page-count` and `.reader-state`
  join the flex-order, measure, and hairline lists (they rendered serif
  white against the rule's own comment); the dead `footer` selector is
  gone; the sheet header scopes its "only sheet" claim (the EPUB reader
  and /basic are recorded exceptions); the ramp comment and spec 4.3 tell
  the truth together now: steps 4 to 5 clear 4.5:1, gold 3 measures
  4.37:1 and its values are stated outside the fill.
- **The contract catches up (spec amendments, one reviewable batch).** §2's
  venv self-contradiction reworded; §4.1 says the caliBlur sheets are not
  served (the theme-1 conditional stays for the rebase diff) and records
  the /basic stock-skin exception with the Kindle-path answer (decision
  #106, 2026-09-14: /basic is not a device surface; the Oasis reads
  through Calibre's own server and KOReader's integration); §4.4 records
  the 2px chart micro-radii exception and the grid series line's mono
  register; §5.3 states the write-guard's real breadth (any linked read
  column, not just enums; the dead enum branch deleted fork-side); §6.2
  gains the series-ledger line; the seven stray curly apostrophes of the
  cquarry-1.1 paste seam are straightened. Last revised moves to
  2026-09-15 (v0.9.10).
- **Fork touches under grant #117, logged in both repos.** The upstream
  "Book N of SERIES" detail line is removed (the Carrel ledger was
  rendering the same fact twice; spec 6.2 carries the line), the vendored
  sheet is refreshed, and the read-guard's redundant enum branch is gone.
  Suite 86 green after each; the fork's patchnotes carry the blitz log.
- **Docs and hygiene.** The 0.5.0 entry gets its dated erratum (the engine
  was cquarry's, not "CalibreQuarry's"; the v2.6+ floor named no release
  that ever existed); the 0.9.9 decision anchors are named in words; the
  roadmap's stale Phase 0/13 headers and the below/above pointer are
  fixed; the Browse-verdict sign-off box is closed as decided-and-shipped;
  the 12 dash surrogates and the apostrophe seam are recast;
  README/CLAUDE/CI point at the script docstring instead of restating the
  guard four times; `*.bak` is ignored and the ruff cache is gone. The
  compound `just sync` recipe vendors both assets then runs both guards,
  and a bare `just` is inert. The report-only selector-vs-DOM linter lands
  clean on the live tree (`just lint-selectors`; it never gates).
- **Gates answered and executed this release.** The GitHub presentation
  batch (above), the CI sibling checkout (above), the historical-correction
  policy (inline dated errata, decided once; the 0.5.0 and 0.9.9 entries
  and now the 0.7.0 entry carry theirs), the spec spelling convention
  (Canadian English, recorded in the spec header, the split normalized),
  the .gitignore prune (to the library, editor/OS, and scratch blocks),
  and the push itself (standing blitz grant). Still Brandon's: the six
  1.0 sign-off boxes and the DNF marking, recorded as reopen conditions
  in `project.done`.

## 0.9.9 (2026-09-13)

### The Categories reposition lands; the contract syncs to the decisions

The 2026-09-12 decision session's Carrel lane, executed as one release
across both repos. The code half is fork 0.6.41; this repo carries the
contract and the theme.

- **The sidebar re-balances (fork 0.6.41).** A compact Categories
  section renders beneath Wings, above Saved Searches, per the
  2026-09-12 decision session's Categories item;
  the tree itself is unchanged, only its position and register (the
  theme's compact rows ship through the canonical sheet, vendored by
  `just sync-theme`). While in the sidebar's code, palette.py's three
  ORM reads (authors, series, tags) moved to cquarry `get_entities()`,
  so the Ctrl-K index is served from the same source as the about-page
  counts, making the decision note's "served from the cquarry category
  counts" true. Fork suite 73 green (two new tests: the sidebar order
  pin, the palette/get_entities lockstep pin); the README screenshots
  are re-photographed for the new order, with the library's checksum
  identical around the session.
- **The single_user.py decorator correction is real now.** The roadmap
  claimed the 154/10 comment fix shipped in 230c42bc; the six-lens audit
  found the file still carrying it. Fork 0.6.41 lands the correction:
  39 upstream across 5 modules, 42 across 10 at smallscope HEAD.
  *(Erratum 2026-09-15: those counts, and their 0.9.8 twin, are counts
  of the decorator family `@login_required_if_no_ano`; bare
  `@login_required` is 0 at the 0.6.26 base, and admin.py's 94 route
  protections ride upstream's wrapper decorators. Neither entry said
  which spelling it meant; spec 11.1 now does.)*
- **The contract syncs to the decided state.** spec §6.3's
  common_filters bullet records the deviation as accepted (the
  2026-09-12 decision session's common_filters item) instead of parked; §4.6 describes the reader theme as shipped, with
  the right hex (dragonBlack3); the header's Last revised moves to
  2026-09-13. README and CI describe the 31-hex pin that Phase 13
  actually ships instead of the retired `:root` declaration guard. The
  glued checkbox in the roadmap is split, Phases 12 and 13 now sit in
  phase order above the sign-off section, and the cquarry three-version
  skew (venv dist-info 1.8.0, editable tree 1.20.0, CI pin 1.17.0) is
  recorded as a noted hazard with its fix shapes.
- **Theme hygiene.** The duplicated category-tree badge block folds
  away (the `.navigation .badge` rule already covered it) and a no-op
  hover restatement is dropped. `just check` and `just check-theme`
  green.

## 0.9.8 (2026-09-11)

### The contract catches up: the data-layer swap, the sealing release, a hardened guard

Carrel ships no application code; every code change lives in the fork
(`Carrel-calibre-web`, `smallscope`, release 0.6.40). What moved here:

- **spec §6.3 is new: the cquarry data layer.** The fork's own Phase 7
  (0.6.30-0.6.39) moved the read surfaces to cquarry's `list_books` behind
  clean-room adapters, and no contract document recorded any of it. The
  new section names the adapter, the surfaces on cquarry, the
  invalidation rule, what deliberately stays on the ORM or the app DB,
  and the common_filters deviation with its decision parked for Brandon.
- **The Phase 13 sealing release is executed (fork 0.6.40).** Eight
  admin-machinery routes sealed (the updater kill chain was two
  unauthenticated requests with self-mintable CSRF), the send/convert
  chain and TaskBackupMetadata refused in code, per-name fault isolation
  for wings and saved searches, OPDS offset/search/pagination hardening,
  honest SearchError-vs-LibraryUnavailable failure classes, and the
  mode=ro attach plus harness-vs-main blueprint parity pinned as
  committed tests. clean_html.py is upstream byte-for-byte again, about.py
  lost its quote reflow, and the fork's logo derivatives are regenerated
  (the Wave artwork had survived in them since the 2026-08-09 fix).
  Fork suite 71 green, from 108 executions for 60 unique tests.
- **The stale contract lines are synced.** The §6.2 removal table is
  repainted with the full seal lists; the decorator counts are corrected
  (39 upstream across 5 modules; 42 across 10 at smallscope HEAD); the
  §8.2 floor says cquarry 1.11.1+ editable; the §3 version clause is true
  again; the dead search.py row is gone from §5.3; §12.3 records the
  analytics ride-along; the four surviving em-dashes are recast (the
  0.9.7 entry's stays baked into the pushed v0.9.7 tag: fixing it is a
  tag force-push call, not taken).
- **The theme guard is hardened.** The palette is pinned (31 hexes from
  spec §4.2 plus §4.3's ramp) instead of derived from `:root`, which was
  a proven bypass; rgb()/hsl()/named colours are refused; `:root` is
  found wherever it sits; and the fork's `icon.svg` is diffed against
  `logo.svg` when the sibling checkout exists. `just sync-logo` is the
  recipe that keeps the derivatives true. Verified Phase 11 style, each
  bypass reintroduced.
- **Decisions recorded.** The homelab auth question is answered: the
  LAN-trust posture stands (spec §11.3; revisit only if the instance
  leaves the LAN). The fork's three audit remainders are routed: the
  audio-branch swap boxed with its work shape, `/basic_book` boxed low
  priority, the deferred OPDS items waived.
- **Phase numbering, disambiguated:** the fork's "Phase 7" is its own
  data-layer swap (0.6.30-0.6.39); this repo's Phase 7 is the single-user
  shim (spec §11). Both are recorded in this file by contract; the fork's
  releases below named 0.6.30 "Phase 7 begins" while this repo's Phase 7
  section is something else entirely.

## 0.9.7 (2026-09-03)

### Phase 7 begins in the fork (0.6.30): the swap's first increments

The contract repo's note for the fork's 0.6.30: the NEW-AUDIT Stage 6
boundary map is written into cquarry's roadmap, and the fork landed the
first data-layer swaps: series awareness through `get_entities` +
`get_all_series`, cover resolution through `get_cover_path` via a shared
mtime-keyed `quarry()` in `library_cache`, and an acquisition-pace ledger
on `/statistics` computed by `cquarry.analytics`. Theme untouched this
round; `check-theme` green.

## 0.9.6 (2026-09-02)

### Phase 12 shipped in the fork; both open verdicts resolved

The code side is the fork's 0.6.29 (its patchnotes carry the detail); this
repo owns the contract half and the version.

- **Contrast verdict resolved (Brandon: move the uses up a step).** The
  information-carrying uses of `--kngw-black6` moved to `--kngw-gray3`
  (4.82:1, AA) in the canonical sheet: sidebar wing and category counts,
  `.nav-head`, `.hero-l`, `.ro-k`, `.hour-tick`, the masthead readout and
  link. black6 keeps the genuinely decorative uses, which is what its
  "muted/disabled" role was fair for. The new `.shelf` block styles to gray3
  from day one. `check-theme` green; vendored copy matches.
- **palette.js verdict resolved (Brandon: drop the fallbacks).** The fork's
  injected palette styles now inherit the sheet's `:root` tokens; nothing
  second-copies the Dragon palette, so the §4.2 guard question is dissolved
  rather than widened.
- **The sheet grows one block** for the fork's Currently Reading shelf
  (`.shelf`/`.shelf-h`/`.shelf-list`/`.shelf-a`), all palette-closed.
- Fork suite 82 → 92 discovered (46 base), green from the deployment venv.


## 0.9.5 (2026-08-30)

Contract note for the fork's cquarry 1.8 sync (fork-side 0.6.28, code lives in
`Carrel-calibre-web` on `smallscope`): the deployment venv is editable from
`~/.gitrepos/cquarry` per §8.2: installed equals repo, closing the drift that
had the instance silently degrading page_count on a stale 1.1.1. The
library_cache UUID read adopts cquarry's `db_uri_ro()` contract (fixing a
latent break on `?`/`#` library paths) while keeping its one-query shape;
analytics adoption remains deferred to cquarry's Phase 7. Fork version 0.6.28
also leapfrogs upstream's in-flight 0.6.27b numbering.

## 0.9.4 (2026-08-30)

README housekeeping from the ecosystem audit: the Status section still said
v0.9.2 and attributed everything remaining to sign-off plus one contrast
question, missing that Phase 12 (the 2026-08-23 code sweep) sits below the
1.0 gate with nine open boxes. Status now reads the real version and names
Phase 12. Nothing in the contract, theme, or fork changes.

## 0.9.3 (2026-08-25)

Contract updates for the fork's cquarry 1.1 adoption (all code lives in
`Carrel-calibre-web`, `smallscope` branch):

- **§8.3 Saved Searches:** Calibre saved searches as browse sections via
  cquarry's `search:"Name"` interpolation.
- **§8.4 Calibre-exact wing layout:** sidebar order/hidden state mirrored from
  `virt_libs_order` / `virt_libs_hidden`.
- **§8.5 Reader state:** detail-page progress and highlight counts from
  cquarry's annotations/position extractors; strictly read-only, never infers
  or sets reading_status.

## 0.9.2 (2026-08-09)

Phase 11, a maintenance sweep. No new surface: a full read of the contract, the
stylesheet, the logo and the tooling, looking for drift and dead code. Nothing
in the running app changes.

- **The spec contradicted itself about the bind address.** §4.4 licensed the
  installed-font exception "only because §11 binds the server to localhost".
  §11.3 has said `0.0.0.0` since 2026-07-24 and already recorded that the
  exception survives on narrower ground, so §4.4 was asserting something false
  about its own spec. The reasoning is now stated once, in §4.4, and §11.3
  points at it instead of restating it. Two copies is how it drifted the first
  time.
- **`logo.svg` was carrying an off-palette colour.** The wave's receding second
  stroke was `#658594`, which is Wave-family and not in the §4.2 table. The
  only place the spec mentions that hex is §4.3's ΔE analysis, as half of a
  pair cited for *failing* the categorical check. It is now dragonBlue2 at low
  alpha, which reads the same and needs no new hex, because §4.2 has no blue
  darker than `#8ba4b0` and hand-picking one is the violation.
- **CI now guards the logo too, and can be run without pushing.** The palette
  check moved out of an inline heredoc into `scripts/check-theme.py`, which
  both CI and the new `just check` run, so they cannot disagree. It gained a
  fourth assertion covering `logo.svg`; the logo had been the one colour-
  bearing asset nothing looked at. `actions/checkout` went to v5.
- **`just check-theme`** diffs the fork's vendored stylesheet against the
  canonical one. `sync-theme` is a one-way copy with no verify, so a hand-edit
  in the fork, which CLAUDE.md forbids, was previously undetectable.
- **Stylesheet.** Dropped a dead `#description p` selector: the id is spelled
  `decription` upstream in all three templates that carry it, and the rule
  above already handles it. Merged the two `@media (max-width: 767px)` blocks
  that sat 260 lines apart. Scoped the detail-page `.publishing-date` and
  `.real_custom_columns` rules under `.book-meta`, which is the only place
  either class appears, and recorded in a comment that they overlap the
  ledger-row rule above and win on source order, so those two rows are
  uppercase at wider tracking while their siblings are not. That disagreement
  is left alone because changing it changes the page.
- **The roadmap's Phase 7 boxes** recorded a `127.0.0.1` bind with no note that
  it was reversed, two screens above an entry saying the opposite.
- Open and not actioned: `--kngw-black6` measures 2.92:1 on the page ground and
  2.65:1 on hover rows, at 10 to 11.5px, wherever it carries information rather
  than decoration. That covers the sidebar wing and category counts, the
  readout keys and the masthead. `roadmap.md` carries the numbers and the
  options; it needs a verdict, not a patch.

## 0.9.1 (2026-08-08)

Reader-theme fix, found during the Phase 5 sign-off read. Selecting any dark
reader theme (Kanagawa included) restyled the chrome but left the book page
white: the class themes style the epub.js iframe's root element, and a book
that ships its own stylesheet (Tor EPUBs declare body background and text
colors) paints right over them. The stock dark and black themes had the same
flaw. `selectTheme` in the fork's `read.html` now also applies
`themes.override()` for background and text color, the inline-important
mechanism font size already used, which epub.js re-applies to every newly
rendered section; the custom theme derives a readable text color from its
background's luminance. Fork suite still green (33 tests).

## 0.9.0 (2026-07-24)

Phase 10: statistics. The last planned phase.

- **`/statistics`**: hero counts, then ranked ledgers for publication decade,
  genre, weekday, format, author, series and publisher. Magnitude rides the
  single gold ramp; identity is position and a direct label. There is no
  categorical colour anywhere, because the Dragon accents fail the categorical
  checks outright (worst adjacent pair delta-E 6.7 for normal vision).
- **Degenerate axes are readouts, not charts.** Rated is 2.1%, status is 98%
  To Read, source is 96% Anna's Archive. Charted, each would be a single
  slice; stated as one line each, they are useful.
- **The 2 a.m. shelf** gets its own hour strip, with the peak named in words
  so the shape is never the only encoding: 02:00, 664 books.
- **Front-page strip**: books, authors, series, rated share, busiest hour, and
  a link through. Only on the whole-library view; beside a filtered wing grid
  a library-wide total would mislead.
- Decades before 1900 bucket into one labelled row. Charted individually they
  were forty rows of one- and two-book decades that flattened the real
  distribution.
- `metadata.db` md5 is identical before and after a full render, so the
  read-only guarantee in spec 7 holds on the new surfaces too.

## 0.8.0 (2026-07-24)

Phase 9: the search bar gains Calibre's grammar. Plus a category browser.

- **Search parity.** The bar evaluates through cquarry's engine instead of
  upstream's FTS5 phrase match, which had no grammar at all and matched every
  field-prefixed query as literal text. Measured against the live library,
  every row inverted: `author:"King"` 0 to 55, `title:Dune` 0 to 11,
  `tags:Fic.Fantasy` 0 to 1368, `rating:>=4` 0 to 130,
  `author:King AND title:Tower` 0 to 1, and `#audience:Rin` 0 to 244. Field
  prefixes, boolean logic, grouping, hierarchical tags, custom columns and
  `vl:` references now behave as they do in Calibre.
- A malformed query reports the grammar's own message instead of silently
  returning nothing. It is a user error, not a 500.
- **Advanced search removed.** Its form built SQLAlchemy filters with `ilike`
  substring semantics that disagreed with the engine, most visibly on tags.
  One grammar or none, and the bar subsumes the form.
- **Category browser**: the dot taxonomy as a collapsible sidebar ledger above
  Wings. Only leaf tags are assigned in this library, so every prefix is
  synthesised as a node and accumulates its descendants, matching the engine's
  hierarchical rule exactly (Fic 3440, Fic.Fantasy 1368, NonFic 3004, all
  equal to cquarry). Ancestors of the active category auto-expand; anything
  else you open persists across page changes.
- Fixed spec subsection numbering left stale by the Carrel rename.

## 0.7.0 (2026-07-24)

Phases 7 and 8: the instance becomes single-user, and the theme stops being
an override.

- **No login.** `cps/single_user.py` authenticates the owner on every
  request, so upstream's 154 `@login_required` decorators pass untouched and
  every future rebase stays clean. `/login`, `/logout`, `/register`,
  `/admin/user/new` and `/admin/usertable` answer 404, and the dead navbar
  links are gone. The server binds `127.0.0.1` only; with no auth, binding
  anything else would hand the library and the admin pane to the network.
  *(Erratum 2026-09-15, under the inline-errata policy decided today: the
  154 figure was a loose substring count, as the roadmap already recorded.
  The real figures are family counts of `@login_required_if_no_ano`: 39
  across 5 upstream modules at the 0.6.26 base, 42 across 10 at HEAD
  counting the fork's own; bare `@login_required` is 0 at base. Spec 11.1
  carries the spelling. The bind advice also aged: the instance rebound to
  `0.0.0.0` on 2026-07-24 under the recorded LAN-trust decision, spec
  11.3.)*
- **caliBlur is gone.** `theme/kanagawa-dragon.css` is now a standalone sheet
  over stock templates rather than an override layer, the same move the GTK
  projects made dropping libadwaita. The recolor generator and its 24 tests
  retire with it; CI now guards the stylesheet's own invariants instead.
- **A ledger, not cards.** Hairline rules, 3px radius, and two type
  registers: serif for prose, titles and book metadata, mono for every label,
  count, nav item and table header. Covers lose the shadow, hover lift and
  5px radius; they are presented by alignment and space.
- **Ctrl-K command palette** over 6,975 destinations (authors, series,
  categories, wings, pages), ported from the Athenaeum static site and cached
  on the library's mtime.
- **Trimmed:** Discover, Hot Books and Top Rated 404 and leave the sidebar,
  which is now Wings alone.
- Fixed the last off-palette colour: stock painted the brand teal at
  `!important`.

Both widths now render exactly dragonBlack1. Under caliBlur desktop rendered
a cool `#3d464f` slate while mobile rendered warm, so the two looked like
different themes; that is what began this phase.

## 0.6.1 (2026-07-24)

Theme fixes found by rendering the app and measuring it, rather than
reading the stylesheet.

- The page background was caliBlur's `blur-light.png`, a raster averaging
  `#3a4853` (cool slate) applied to `body` at `!important`. Desktop
  rendered `#3d464f` while the mobile breakpoint correctly rendered
  dragonBlack0, so the two widths looked like different themes. The noise
  grain is kept, the slate plate dropped, and dragonBlack1 shows through.
  The detail page's blurred-cover backdrop lives on `.blur-wrapper` and is
  deliberately untouched.
- `recolor_caliblur.py` matched `#hex` only, so every `rgb()`/`rgba()`
  value passed through un-themed and any rule whose colors were all rgba
  was never emitted for review at all. It now normalizes rgb to hex and
  reuses the existing role map, preserving the alpha channel verbatim.
  Pure black is skipped deliberately: every `rgba(0,0,0,x)` in caliBlur is
  a drop shadow, where black is already correct. 8 new tests, 24 total.
- `.alert-danger` kept caliBlur's orange `#ff5533` at 30% (its background
  was written as rgba, so the generator never saw it). Now dragonRed.
- The cover-placeholder gradients kept a neutral `rgba(50,50,50,.5)` while
  their hex half had become dragonBlack2, blending cool into warm on the
  most cover-forward surface in the theme. Now dragonBlack2 throughout.
- `.btn-danger` was light text on dragonRed at 2.06:1. Near-black on the
  same fill gives 5.65:1 and keeps the destructive signal.
- Book titles rendered dragonWhite instead of the intended fujiWhite: the
  generated `.container-fluid .book .meta .title` (0-4-0) outranks a plain
  `.book .meta .title` (0-3-0) regardless of source order, so the polish
  layer was silently losing. Matched the selector.

The generated block is now free of off-palette color: zero stray hex, zero
stray rgb.

## 0.6.0 (2026-06-11)

Phases 5 and 6: the EPUB reader theme and the test suite.

- EPUB reader gains a "Kanagawa" theme (dragonBlack3 page, dragonWhite
  text, oldWhite chrome) in `epub_themes.css` and the `read.html`
  selector, wired identically to the five stock themes.
- Fork test suite (`tests/`, unittest, 11 tests, ~0.4s): boots the real
  app via `create_app` against a sandboxed fixture library whose schema is
  dumped from a real Calibre metadata.db (`tests/calibre_schema.sql`).
  Covers enum-column detection, all four status badges (including DNF,
  which the live library cannot exercise), exact Read/Unread membership,
  toggle refusal with checksum proof, the bool path failing safely under
  mode=ro, a direct SQL write rejected as readonly, trimmed routes, wings
  names/counts/filtering (including the vl: cross-reference and the empty
  wing), and mtime cache invalidation.
- Harness lessons recorded: create_app's updater/APScheduler threads must
  be stopped in tearDownModule or the interpreter hangs at exit; cli arg
  parsing requires a scrubbed sys.argv; cc_classes needs one forced
  connect before the first request.
- The shell alias pair was updated for run-from-source (`enter-cps`
  absolute path; `cps` now runs the fork with CALIBRE_DBPATH).

## 0.5.0 (2026-06-11)

Phase 4: Wings. The library's 31 virtual libraries (plus Unsorted) are now
first-class browse sections in the web UI.

- New `cps/wings.py`: reads `virtual_libraries` from metadata.db's
  preferences table and evaluates each wing's Calibre search expression
  with CalibreQuarry's engine (`CalibreDB.resolve_vl`, which handles `vl:`
  cross-references, so Unsorted parses). Results cached keyed on
  metadata.db mtime; any library change invalidates on the next request.
- Sidebar "Wings" section (in the slot shelves vacated) with live counts;
  `/wings/<name>` renders the standard cover grid, title-sorted, with
  working pagination; unknown wings 404. The index sort header is gated
  off for wings (it builds section URLs that cannot exist for a wing and
  500d; found in verification).
- cquarry (v2.6+, editable from ~/.gitrepos/CalibreQuarry) becomes the
  fork's one extra dependency. First cross-project consumption of its
  search engine.
  *(Erratum 2026-09-15: both engine references in this entry are wrong.
  The engine was, and is, cquarry's (`cquarry.search`, editable from
  ~/.gitrepos/cquarry); CalibreQuarry is a different repo and never
  housed it, and the v2.6+ floor was dead as written: no cquarry release
  ever carried it (the tags begin at v1.9.0). The 0.9.8 correction pass
  fixed spec 8.2 only and flagged this entry; the entry now carries the
  correction it deserved.)*
- Verified on a scratch instance: all 32 sidebar counts match
  `cquarry --wings` exactly; spot-checked wings hold exactly their books;
  empty wing renders; library checksum unchanged.

## 0.4.0 (2026-06-11)

Phase 3: the library's reading_status, read-only, plus the hard read-only
guarantee.

- The fork now accepts enumeration custom columns as the linked read column
  and the instance links cc2 (`reading_status`). Enum branches added to both
  query builders (`generate_linked_query` AND `get_book_read_archived`; the
  second one was missed by the research map and found when the badge showed
  To Read on a Read book), joining through the normalized link table.
- Detail page shows a read-only 4-state badge (Read / Reading / To Read /
  DNF in Dragon colors) instead of the toggle checkbox; grid read-ticks
  accept the enum value; Read/Unread sections and advanced search project
  Read == 'Read'.
- Write-guard: the toggle endpoint refuses with "Read status is managed in
  Calibre and is read-only here" (HTTP 400).
- metadata.db is now attached `mode=ro` at both attach sites; the web app
  cannot write the library by construction.
- Verified on a scratch instance: badges exact for all three live statuses,
  read section paginates to exactly 149 books (matches SQL), checksum
  identical across a full browse session, validator at 0 errors.

## 0.3.0 (2026-06-11)

Phase 2: the feature surface trimmed to browse / search / read / download.

- New `cps/smallscope.py` in the fork: `trim()` installs before_request 404
  guards on unused blueprints ahead of registration, so `url_for` keeps
  resolving and the diff stays rebase-friendly. Disabled: tasks, shelf,
  editbook, remotelogin.
- Template removals: Tasks navbar item; the entire shelves sidebar section
  and detail-page shelf toolbar (the slot is reserved for Wings);
  send-to-eReader buttons and the per-user eReader email field; the Edit
  Metadata button; mass mark-read radios in the list view.
- Config baseline (spec §6.1) applied; only `config_embed_metadata` needed
  flipping, the rest were already off. Kobo per-user UI stays config-gated.
- Verified: trimmed routes 404, login renders themed, auth redirects
  intact, Jinja syntax pass on all edited templates.

## 0.2.0 (2026-06-11)

Phase 1: the Kanagawa Dragon theme, live on the instance.

- `scripts/recolor_caliblur.py`: stdlib generator that parses caliBlur.css
  (+ caliBlur_override.css) and rewrites the marked recolor block in the
  theme sheet, mapping every hardcoded caliBlur color to its Dragon
  equivalent by role (spec §4.3). ~176 rules; media-query nesting and
  !important flags preserved; @keyframes recolored whole. 16 unit tests
  (`just test-theme`); regenerate with `just regen` after upstream caliBlur
  changes.
- Hand polish layer in `theme/kanagawa-dragon.css`: warm oldWhite headings,
  cover-forward grid treatment (radius, shadow, hover lift), quiet
  author/series text, subdued read badge, dragonYellow rating stars, warm
  links/buttons/focus ring, and `.kngw-status-*` badge classes ready for
  the Phase 3 reading-status display.
- Fork wiring: `kanagawa-dragon.css` linked after `caliBlur_override.css`
  in `layout.html` (vendored via `just sync-theme`); favicon/icon assets
  regenerated from `logo.svg`; instance flipped to the caliBlur base theme
  (`config_theme = 1`).
- justfile: new `regen` and `test-theme` tasks.

## 0.1.0 (2026-06-11)

Project scaffold.

- Repos established: `Carrel` (project home) and
  `Carrel-calibre-web` (fork of janeczku/calibre-web; branch
  `smallscope` cut from tag 0.6.26, upstream remote wired).
- Documentation framework: README, spec.md (full contract: palette and
  caliBlur mapping, feature-removal lists, read-only reading_status
  semantics, metadata.db mode=ro guarantee, Wings design, testing
  contract), roadmap.md (Phases 0-6), CLAUDE.md, .gitignore, GPL-3.0
  LICENSE, logo.svg, VERSION, justfile.
- Theme stub: `theme/kanagawa-dragon.css` with the pinned Dragon palette
  as CSS custom properties (palette sourced from kanagawa-dragon-nvim-emacs).
- No fork code changes yet; baseline is stock 0.6.26.
