# Carrel: Specification

The contract for the Kanagawa Dragon calibre-web theme and its companion fork.
Read this before changing semantics in either repo.

Last revised: 2027-01-01 (v0.9.15). Companion repo: `Carrel-calibre-web`
(fork of `janeczku/calibre-web`; all code changes live there on the
`smallscope` branch). This repo holds the theme source, the documentation
contract, and glue tooling.

Spelling: Canadian English (colour, -ize; licence the noun, license the
verb; "gray" in prose follows the CSS token names). Decided 2026-09-15;
code identifiers and historical release records are exempt.

---

## 1. Purpose

A personal web front-end for Brandon's curated Calibre library (12,300+ books,
single-tag dot taxonomy, 34 virtual-library wings, validator-enforced metadata)
that:

1. Looks like the rest of his environment (Kanagawa Dragon), is warm and
   inviting, and puts the curated covers first.
2. Exposes only the features actually used: browse, search, read, download.
3. Understands the library's own metadata model: the `reading_status`
   enumeration column and the wing system, both of which stock calibre-web
   ignores.
4. Can never write to `metadata.db`. The library has exactly one writer
   (Calibre desktop plus the curation toolchain, always with Calibre closed);
   this project is a reader, enforced at the SQLite connection level.

## 2. Components

| Repo | Role |
| --- | --- |
| `Carrel` (this repo) | Theme source (`theme/`), spec, roadmap, patchnotes, glue (`justfile`). The documentation here is the contract for both repos. |
| `Carrel-calibre-web` | Fork of calibre-web. Branch `smallscope`, cut from tag `0.6.26`. All Python/template/CSS changes are commits on this branch. |

Division of labour: the theme is developed here in `theme/kanagawa-dragon.css`
and vendored into the fork at `cps/static/css/kanagawa-dragon.css` via
`just sync-theme`, so the fork remains self-contained and runnable on its own.
The canonical copy is always this repo; never hand-edit the vendored copy.
`check-theme.py` byte-compares the two whenever it can see the fork, in CI on
pushes and pull requests alike, so a theme change is pushed to the fork first.

Deployment: the calibreweb wheel is uninstalled from the venv and the fork
runs from source (the git tree at tag 0.6.26 has no `src/` packaging layout,
so editable installs are not possible; `python cps.py` is upstream's
supported source-run mode):

```sh
CALIBRE_DBPATH=~/.calibre-web ~/.local/share/carrel/venv/bin/python \
    ~/.gitrepos/Carrel-calibre-web/cps.py
```

`CALIBRE_DBPATH` points at the existing settings directory
(`~/.calibre-web/`: `app.db`, `.key`, logs), so users and configuration
carry over from the wheel install. `app.db` is independent of the library
and safe to touch.

## 3. Base version and upstream policy

- Base: calibre-web `0.6.26` (tag), Python 3.15 venv at `~/.local/share/carrel/venv/`.
- **The base stays put and fixes are ported** (decided 2027-01-01). Upstream
  0.6.28 rebuilt every template on Bootstrap 5 and moved them into
  `cps/themes/`. The sheet (§4) is written against Bootstrap 3, so that move is a
  rewrite of the theme, not a rebase. Each new upstream tag is read commit by
  commit, and a fix is ported when it reaches a surface this fork serves, with a
  test and the upstream hash in the patchnotes. Reviewed through 0.6.28 (fork
  0.6.57).
- Versioning: the fork tracked upstream's number until 0.6.28, when it began
  carrying its own `STABLE_VERSION` in `cps/constants.py` (leapfrogging
  upstream's in-flight 0.6.27b); this repo's release identity lives in
  `VERSION`. Each moves only when its own release is cut.
- If a rebase is ever wanted, it is deliberate, not automatic: fetch upstream,
  read the release notes, rebase `smallscope` onto the new tag, re-run the fork tests,
  re-verify the feature-removal list (section 6) against new UI surface.
- License: GPL-3.0 in both repos (calibre-web is GPL-3.0; the theme targets
  its templates, so everything stays aligned).

## 4. Theme

### 4.1 Mechanism

The theme is an **owned stylesheet over stock calibre-web templates**. caliBlur
is not used: `config_theme` is 0 (stock), `caliBlur.css` and
`caliBlur_override.css` are therefore not served (the theme-1 conditional that
still carries their link tags is kept to keep the upstream diff small), and
`theme/kanagawa-dragon.css` is the single sheet the app surfaces load.

One recorded exception: the simple-theme surface (`/basic`, `/basic_book`,
`basic_layout`) loads only stock `basic.css` and is not themed. Decision
2026-09-14 (#106): /basic is not a device surface; the Oasis reads through
Calibre's own web server and KOReader's Calibre integration, so nothing rides
on it. "Single sheet" in this section means the app surfaces. The error page
extends no layout but does load the sheet, last, as the layout does.

This is the same move the GTK side of the portfolio made when it dropped
libadwaita: stop overriding a vendor theme and own the surface instead. The
override era is documented in §4.7 for the record.

Consequences, all intended:

- The generated recolour block and `scripts/recolor_caliblur.py` retire. There
  is no vendor palette left to map, so the generator and its tests are removed
  rather than maintained.
- Layout is written against stock templates, which are plainer and far shorter
  than caliBlur's, so selectors get shorter and specificity fights disappear.
- caliBlur's raster backgrounds (`blur-light.png`, averaging `#3a4853`, a cool
  slate applied to `body` at `!important`) go with it. They were unreachable by
  any colour-level override and were the single largest source of drift from the
  palette below.

### 4.2 Palette

Source of truth: the Dragon palette as pinned in Brandon's
`kanagawa-dragon-nvim-emacs` port (which follows `rebelot/kanagawa.nvim`).

| Token | Hex | Role here |
| --- | --- | --- |
| dragonBlack0 | `#0d0c0c` | Deepest background (modals, wells) |
| dragonBlack1 | `#12120f` | Page background |
| dragonBlack2 | `#1D1C19` | Alternate surface |
| dragonBlack3 | `#181616` | Primary surface (cards, navbar) |
| dragonBlack4 | `#282727` | Raised surface, hover background |
| dragonBlack5 | `#393836` | Borders, dividers |
| dragonBlack6 | `#625e5a` | Decoration and placeholders, never information |
| dragonWhite | `#c5c9c5` | Body text |
| oldWhite | `#C8C093` | Headings, emphasized text (the "warm" anchor) |
| fujiWhite | `#DCD7BA` | High-emphasis text on hover/focus |
| dragonGray / 2 / 3 | `#a6a69c` / `#9e9b93` / `#7a8382` | Secondary text, metadata lines |
| dragonOrange | `#b6927b` | Primary accent (links, active nav, buttons) |
| dragonOrange2 | `#b98d7b` | Accent hover |
| dragonYellow | `#c4b28a` | Secondary accent (badges, ratings) |
| dragonRed | `#c4746e` | Destructive/error, DNF badge |
| dragonGreen | `#87a987` | Success, Read badge |
| dragonGreen2 | `#8a9a7b` | Subtle success |
| dragonBlue2 | `#8ba4b0` | Info accents, Reading badge |
| dragonAqua | `#8ea4a2` | Quiet accents |
| dragonTeal | `#949fb5` | Quiet accents |
| dragonPink | `#a292a3` | Sparingly, if at all |
| dragonViolet | `#8992a7` | Sparingly, if at all |
| dragonAsh | `#737c73` | To Read badge, placeholders |
| samuraiRed | `#E82424` | Hard errors only |
| roninYellow | `#FF9E3B` | Hard warnings only |

### 4.3 The chart ramp (statistics surfaces)

The Dragon palette is deliberately muted, which makes it excellent for prose
and unusable for "colour equals category". Measured against the categorical
checks (OKLab, dark surface `#12120f`):

- The six natural accents fail. Worst adjacent pair `#8ba4b0` / `#87a987` is
  ΔE 6.7 for **normal** vision, below the floor of 15, and five of six fall
  under the chroma floor (they read as gray).
- Even a best-case three-hue set chosen for maximum spread fails
  (`#c4746e` / `#658594`, ΔE 15.0 normal, 5.7 protan).

This is a property of Kanagawa, not a tuning problem, so §12 encodes magnitude
with **one sequential ramp** and encodes identity with position and labels:

| Step | Hex | OKLab L | Contrast on `#12120f` |
| --- | --- | --- | --- |
| gold 1 | `#3a3222` | 0.321 | 1.48:1 |
| gold 2 | `#5d5039` | 0.438 | 2.39:1 |
| gold 3 | `#8a7853` | 0.580 | 4.37:1 |
| gold 4 | `#a89571` | 0.678 | 6.44:1 |
| gold 5 | `#c4b28a` | 0.769 | 9.01:1 |

Monotonic in lightness by construction. Steps 4 to 5 clear 4.5:1 and are the
only ones permitted to carry a label directly on the fill; gold 3 measures
4.37:1, so its values are stated outside the fill.

**Text contrast is a checked property.** `check-theme.py` computes WCAG 2.1
contrast from the `:root` hexes and refuses any pinned pair below 4.5:1: white,
oldWhite and gray 3 on black 1, black 0 on red, and gold 4 and 5 on black 1.
Text that carries information uses gray 3 or lighter. black 6 measures 2.92:1
on black 1 and is for decoration only, so it is deliberately not a pair.

**Rule: no categorical colour anywhere.** Where a chart shows more than one
category, identity comes from position, a direct text label, and a hairline
gap. Colour may reinforce; it may never be the sole encoding.

### 4.4 Design principles

The register is **a dark reading room wired into a terminal**: library-forward
prose, instrumentation in a mono voice. The structure is adapted from Brandon's
Athenaeum static site so the two read as one property. Nothing is named after
it, nothing links to it; the borrowing is structural only.

1. **Covers carry the colour.** Surfaces stay in the near-black dragonBlack
   range with low-saturation text; the curated covers are the most saturated
   objects on every page. No loud chrome accent (the stock golden `#F9BE03`
   is exactly what we are removing).
2. **Warm, not clinical.** oldWhite headings, dragonOrange/dragonYellow
   accents; the blue/violet side of the palette is for small informational
   touches only.
3. **Ledgers, not cards.** Rows share hairline borders (dragonBlack5) and
   align to a common grid. No filled floating tiles, no drop shadows, no hover
   lift. `--radius` is 3px everywhere; the chart micro-radii (`.stat-track`,
   `.hour-bar` and `.cell` at 2px) are the recorded exception, because 3px on an 8px bar
   is half its height. A cover is presented by spacing and
   alignment, not by a raised surface. *(This reverses the Phase 1 cover
   treatment, deliberately.)*
4. **Two type registers.** Prose, titles, and book metadata are set in
   `--serif`; all chrome, labels, counts, nav, and table headers are `--mono`,
   uppercase and tracked. The split is what makes the instrumentation read as
   instrumentation. One deliberate boundary case, recorded: the book grid's
   series line rides the mono register (it is a locator line, sibling to the
   counts), while the detail page's series statement is serif book metadata.
   Figures read as data are always mono. EB Garamond Absinthe draws only
   old-style numerals, whatever the numeral features ask for.
5. **Readability beats density.** Still a reading room. §12 is the one
   dashboard surface, and it is built from readout rows rather than gauges.

**Font policy (a documented exception).** Principle 4 names installed families:
`--serif` leads with `"EB Garamond Absinthe"` and `--mono` with
`"JetBrains Mono"`. This is an explicit, bounded exception to the global "never
assume an installed font" rule. It was originally licensed by the `127.0.0.1`
binding, which made the instance a single-machine surface exactly like
Athenaeum; §11.3 rebound the server to `0.0.0.0` on 2026-07-24, so the licence
is now the narrower one recorded there. The fonts are named for Brandon's own
browser, and both stacks end in generic families (`serif`, `ui-monospace`), so
any other device on the network degrades to a system serif and mono rather than
breaking. Note that plain `"EB Garamond"` must **not** lead the stack: on this
machine it resolves to Söhne, a sans.

### 4.5 Assets

Project `logo.svg` lives in this repo and is the single source. `just
sync-logo` cuts the fork's derivatives from it (`cps/static/icon.svg` as a
byte copy, `icon.png` and `favicon.ico` as renders), and `check-theme.py`
diffs the fork's icon.svg against logo.svg when the sibling checkout exists.
The guard exists because the derivatives once kept rendering the pre-fix
Wave artwork for a month after the canonical file was corrected. Whether the
favicon wants a simplified variant rather than a resize is a sign-off
question.

### 4.6 Reader theming (Phase 5, shipped)

The EPUB reader (`read.html`) has its own theme selector and isolated styles
(`epub_themes.css`); it does not inherit the app theme. The "Kanagawa"
reading theme (dragonBlack3 page, dragonWhite text, oldWhite chrome title)
ships alongside the five stock themes. PDF/comic/DJVU readers keep their
stock styling.

### 4.7 The override era (historical)

Through v0.6.x the theme was an override layer on top of caliBlur, generated by
`scripts/recolor_caliblur.py`: roughly 178 rules whose caliBlur colours were
mapped to Dragon equivalents by role, plus a hand-curated polish layer. It is
recorded here because the approach was sound for its constraints and because
its failure modes are the argument for §4.1:

- **Rasters are unreachable.** caliBlur's page background is a PNG, so no
  colour-level generator could ever retheme it.
- **Specificity outranks source order.** caliBlur's selectors are long
  (`.container-fluid .book .meta .title`, 0-4-0), so hand-written polish rules
  were silently losing to generated ones despite loading later.
- **Notation coverage is a trap.** The generator matched `#hex` only, so
  colours written as `rgba()` passed through un-themed and rules containing no
  hex at all were never emitted for review.

None of these are fixable in an override; all of them disappear when the sheet
is owned.

## 5. Read status: the `reading_status` enumeration

### 5.1 The problem

Stock calibre-web links read status only to **bool** custom columns
(`admin.py:282` and `:959` filter `datatype == 'bool'`); with no linked
column it tracks read state in its own `app.db` table (`ub.ReadBook`).
The library's status column is cc2 `reading_status`, an **enumeration**:
`To Read` (default), `Reading`, `Read`, `DNF`. It is Brandon-curated and
must never be machine-written.

### 5.2 The contract

- The fork accepts enumeration columns for `config_read_column` and the
  instance links cc2.
- Status is **read-only from the web**. The web UI displays it; changes
  happen in Calibre desktop only.
- Boolean projection where calibre-web needs a binary answer:
  `read == (value == 'Read')`. Everything else (`To Read`, `Reading`, `DNF`,
  no value) counts as unread for section/filter purposes. The 4-state badge
  on the detail page always shows the true value, so no nuance is lost.
- Badge colours: Read = dragonGreen, Reading = dragonBlue2, To Read =
  dragonAsh, DNF = dragonRed (muted treatments per section 4.4).

### 5.3 Code paths (researched against 0.6.26)

| File | Change |
| --- | --- |
| `cps/admin.py:282, 959` (incl. `check_valid_read_column`) | Accept `datatype.in_(['bool', 'enumeration'])`. |
| `cps/db.py:811` `generate_linked_query` | Enum branch: bool columns join the value table directly (`read_column.book == Books.id`); enumeration is normalized, so join `books_custom_column_N_link` then the value table, selecting the string value. Idiom precedent: restricted-column filter at `db.py:786-809`. |
| `cps/db.py:729` `get_book_read_archived` | Same enum branch; this is a SEPARATE query builder used by the detail view (and basic theme) with its own bool-only join. Found during verification: for enum classes the `.book` access raises AttributeError, silently swallowed by the surrounding except, yielding None. |
| `cps/web.py:1644` | Detail view: `entry.read_status = (value == 'Read')` for enum; also expose the raw label for the badge. |
| `cps/web.py:747-749` | Read/Unread sections: enum filter per 5.2. |
| `cps/helper.py:306-351` `edit_book_read_status` | Hard write-guard: with any linked read column configured, the toggle refuses and returns an error (the refusal is broader than the enum case; the enum branch that used to sit beside it returned the same string and was removed 2026-09-15). `/ajax/toggleread` therefore never writes. |
| `cps/templates/detail.html:255-264` | Replace the read checkbox with the read-only 4-state badge. |

## 6. Feature surface

### 6.1 Removed by configuration (documented baseline, no code)

Applied in the admin UI and recorded here so the instance is reproducible:
uploads off, anonymous browsing off, public registration off, magic-link
remote login off, Kobo sync off (its per-user fields are stock config-gated
UI: they vanish with the setting and were never patched), Goodreads off,
embed-metadata-on-download off. Sidebar sections (ratings, formats,
publishers, hot books, etc.) are per-user `sidebar_view` bitmask settings
(`constants.py` `SIDEBAR_*`), set per account rather than patched.

### 6.2 Removed by patch (config cannot hide these)

| Surface | Where |
| --- | --- |
| Tasks page and navbar link | layout templates, tasks routes disabled |
| Shelves UI (sidebar section, create/edit) | layout templates, shelf routes disabled; Wings replace shelves as the grouping concept |
| Send-to-eReader / email machinery | the detail-page button (template); since 0.6.40 the chain itself is stubbed in `helper.py`, so no SMTP config or `kindle_mail` value can queue a send or an `ebook-convert` run |
| Upload and web metadata editing entry points | navbar/detail edit buttons, editbooks routes disabled |
| Mass mark-read buttons | `book_table.html` |
| Upstream "Book N of SERIES" detail line | `detail.html`; the Carrel series ledger (series, this book's number, held/gap counts) is the one statement of series placement (2026-09-15) |
| Registration/magic-link remnants, Goodreads settings | templates and admin panes |

Sealed paths as of 0.6.40 (Phase 13), two lists: the browse cut in
`cps/smallscope.py` (`/hot`, `/rated`, `/discover`, `/advsearch`, `/table`,
`/ajax/listbooks`, `/ajax/table_settings`), and in `cps/single_user.py` the
credential five plus the admin machinery the credential seal never met
(`/get_update_status`, `/get_updater_status`, the user AJAX trio
`/ajax/listusers` / `/ajax/editlistusers/<param>` / `/ajax/deleteuser`,
`/ajax/pathchooser`, `/shutdown`, `/reconnect`). The metadata-backup task is
refused in code rather than sealed by path; a `metadata.opf` backup writes
into the book folders and the read-only commit only failed closed by
operation order. The mode=ro attach itself is pinned by committed tests:
PRAGMA `database_list` shows the library attached to the pooled connection,
and an UPDATE through the session raises.

Rule: routes are **disabled** (404/registration removed), not deleted, when
that keeps the diff small and rebase-friendly. The one deletion is 0.6.36's
removal of the dead ORM behind the already-sealed advanced search (§13.2a):
deliberate, patchnoted, and recorded here since 2026-09-11. Users: exactly
one, the owner. Multi-account operation was dropped in favour of §11; there
is no content restriction because there is nobody to restrict.

### 6.3 The cquarry data layer (smallscope Phase 7, 0.6.30-0.6.39)

The biggest structural change in the fork's history, recorded here because
spec carries the contract for both repos and this swap had none of it: since
0.6.30 the read surfaces resolve and page through cquarry, not the ORM.

- `cps/quarry_grid.py` is the adapter. cquarry's `list_books()` pages the
  rows, and clean-room proxies expose exactly the attribute surface
  `index.html`, `detail.html` and `feed.xml` render (the fork is GPL,
  cquarry is MIT; only calls flow this direction). `build_detail()`
  precomputes the detail page, `SEARCH_SORTS` maps the sort header onto
  `list_books` keys, and entity id sets resolve rows-side against the
  cached rows, so no per-entity queries and no new cquarry API were needed.
- The surfaces on cquarry: wings, saved searches, categories, the search
  results page and /basic (spec 13's one grammar), the front page,
  read/unread and archived grids, the entity browses (authors, series,
  publishers, tags, languages, ratings, formats), the about-page counts,
  and the OPDS book feeds.
- `cps/library_cache.py` owns invalidation: every derived surface keys on
  metadata.db's mtime AND the library's identity UUID (spec 7's read-only
  posture is what makes an mtime a sufficient version). Delivery is
  stale-while-revalidate (amended 2026-11-04, Brandon's call): Calibre
  desktop touches the mtime every few seconds, which under the old
  rebuild-inline-on-change rule rebuilt everything on nearly every request
  (10-12s pages, measured). The first build is inline; a moved signature
  now serves the last good value and re-derives in one background thread,
  throttled (rebuild only once the signature holds ~10s steady, or the
  value passes ~120s of age; staleness stays bounded during endless
  churn). A vanished library still raises: the 503 convention never
  serves stale over an unreadable library.
- Library data still read through the ORM, read-only and low priority
  (boxed in the roadmap): `/basic_book`'s detail read, the entity overview
  pages (`/author`, `/series` and their siblings), the typeahead
  endpoints, and in OPDS the read, unread and shelf feeds and the
  Calibre-Companion JSON. The audio branch of `read_book` left this list in
  fork 0.6.42, and the detail page's custom-column lookup in 0.6.55.
- Custom columns on the detail page come from `build_detail()`, composite
  columns included. The read column keeps its own badge (§5) and
  `config_columns_to_ignore` applies. Empty values render nothing. cquarry's
  template evaluator does not cover Calibre's whole template language. Since
  3.22.0 it selects a single identifier, and a template it cannot evaluate is
  empty both here and in search, never a raw value.
- In the app DB by design: the state behind the hot/downloaded/archived
  grids (download counts, user downloads, archived state), kobo (off), and
  everything else in calibre-web's own `app.db`.
- Known deviation, accepted (2026-09-12): the cquarry grids skip
  upstream's `common_filters` (archived, language, denied tags), so under
  this instance's single-user config archiving a book hides it from
  nothing. The deviation is the accepted price of the data layer; if the
  instance ever needs the filters, this bullet is where the change gets
  specified.

## 7. Read-only metadata.db guarantee

Stock calibre-web attaches `metadata.db` read-write
(`db.py:690-718`, SERIALIZABLE, no WAL). The fork attaches it read-only
(`file:...?mode=ro` URI). Combined with sections 5 and 6 this turns "the web
app should not write the library" into "the web app cannot write the
library." calibre-web's own `app.db` (users, settings) remains writable; it
is a separate SQLite file outside the library.

Implication to respect in all future work: any feature that would write
`metadata.db` is out of scope by construction. If one is ever wanted, it
goes through the library's curation workflow instead (Calibre closed,
backup, single transaction, validator to 0 errors).

## 8. Wings (virtual libraries)

### 8.1 The problem

The library's wings (34 on 2027-01-01) live as Calibre search expressions in the
`virtual_libraries` key of `metadata.db`'s `preferences` table. Stock
calibre-web never reads that table (confirmed: zero references) and offers
only its own shelf system, which duplicates curation state.

### 8.2 The contract

- New module `cps/wings.py` in the fork reads the `virtual_libraries` JSON
  and evaluates each wing's expression to a set of book ids using
  **cquarry's search engine** (`search(expr) -> set[int]`, a
  stdlib-faithful port of Calibre's expression grammar including `vl:`
  references, so the self-referential Unsorted wing parses correctly).
  The fork's floor is cquarry 3.22.0, the version its CI pins: composite
  columns need it to select a single identifier. The
  `safe_regex` screen over the `search:`/`vl:` bodies the search bar expands
  needs 2.19.2, and the reader's position check (§8.5) needs 3.15.0; the
  sidebar's own evaluation is unscreened (§13.2). It installs
  into the deployment venv from PyPI, with the fork CI pinning the
  matching git tag.
- cquarry opens the DB strictly read-only by its own contract, consistent
  with section 7.
- Caching: wing name -> id set, keyed on `metadata.db` mtime; a library
  change serves the previous set while the shared stale-while-revalidate
  rule (spec 6) re-derives it in the background.
- UI: a "Wings" sidebar section listing wings with counts; `/wings/<name>`
  renders the standard book grid filtered by `Books.id.in_(ids)`.
- Wings are read-only views. Creating/editing wings happens in the library
  workflow (Calibre preferences / curation SQL), never from the web.
- Dependency note: cquarry installs into the deployment venv from PyPI
  (the fork CI pins the matching git tag). This is the first
  cross-project consumption of cquarry's search engine; it is a
  standing candidate for the library-graduation conversation if it
  grows.

### 8.3 Saved Searches (cquarry 1.1)

Calibre's named searches (`preferences.saved_searches`) become a second
sidebar section, `/saved/<name>`, resolved through cquarry's
`search:"Name"` interpolation with cycle detection and strict errors on
unknown names. Sidebar, search bar and desktop Calibre cannot disagree
about what a saved search matches: all three evaluate the same grammar. A
saved search matching nothing renders an empty grid, never a 404; an
unknown name is a 404.

### 8.4 Calibre-exact wing layout (cquarry 1.1)

The sidebar follows the stored tab order (`virt_libs_order`) and drops
what Calibre hides (`virt_libs_hidden`) via `get_vl_ui_state()`. Unknown
names keep alphabetical order after the ordered ones; the route of a
hidden wing 404s. The web room's layout is, by construction, the desktop
GUI's layout.

### 8.5 Reader state (cquarry 1.1)

The detail page shows latest-device reading progress
(`last_read_positions`, most recent `epoch_time` wins) and highlight count
(`annotations`) through a `carrel_reader_state` template global backed by
cquarry's extractors. Absent data renders nothing; extractor failure
degrades to the same. Reading state itself stays write-only from Calibre's
side; this surface never infers or sets it (see the library's rules on
reading_status).

The browser reader opens at a device position only when the browser has no
bookmark of its own. The newest position for the format decides, validated
with cquarry's `collapse_cfi()`: a range opens at its start, and a value that
is not a complete CFI is dropped, so the book opens at the beginning.

cquarry can also read annotations for export, entity notes, per-book `data/`
files, Calibre's full-text index and a book's OPF. None is built: the library
holds no data for them (checked 2027-01-01). The fork's roadmap records what
reopens each one.

## 9. Testing

- Fork tests live in `Carrel-calibre-web/tests/` (upstream keeps its
  test suite in a separate repo, so this directory is ours), `unittest`
  style, mirroring cquarry's conventions.
- Fixture: a generated `metadata.db` whose table schema is dumped from a
  real Calibre library (`tests/calibre_schema.sql`; tables only, no
  triggers so inserts need no `title_sort`, FTS and custom_column tables
  excluded), plus hand-written custom columns, one per datatype the detail
  page renders, and a `preferences` row with wing expressions including a `vl:`
  cross-reference. Regenerate the dump if a future Calibre migration
  changes the schema.
- Harness: boots the real app (`create_app`) in a sandbox `CALIBRE_DBPATH`,
  mirrors `main()`'s blueprint registration (keep in sync on rebases), and
  must stop the updater/APScheduler threads in `tearDownModule` (they are
  non-daemon and otherwise hang the interpreter at exit).
- Coverage contract: enum linked-query projection (5.2/5.3), Read/Unread
  filters, the write-guard (toggle endpoint refuses), wing evaluation and
  mtime cache invalidation, and Flask test-client smoke checks (detail page
  renders the badge; `/wings/<name>` renders; disabled routes 404), every search
  the statistics page links to (§12.1), and each ported upstream fix (§3).
- Never test against the real library with anything write-capable. Read-only
  verification against the real library is allowed and expected (section 10).

## 10. Verification (per phase, against the real library)

1. Server up via `just serve` (or the `cps` alias); browse, search, open a book,
   read an EPUB.
2. Read status: badge matches known books (cross-check with
   `cquarry --search 'tags:... and #reading_status:...'`); Read/Unread section
   counts correct; toggle endpoint returns the refusal error.
3. Wings: web counts match `cquarry --wings` exactly.
4. Integrity: `metadata.db` checksum identical before/after a full browse
   session; `validate_library.py` stays at 0 errors.

## 11. Single-user operation

This instance has exactly one reader. Authentication is therefore removed as a
concept, not merely bypassed.

### 11.1 The contract

- No credential is ever requested. `/login`, `/logout`, and registration
  answer 404 through the same route-disable pattern as §6.2, which since
  0.6.40 also covers the admin machinery: the updater pair, the user
  management AJAX trio, `/ajax/pathchooser`, `/shutdown`, `/reconnect`.
- Every request runs as the owning admin account.
- The `user` table and `flask-login` stay in the tree. All upstream login
  decorators stay exactly where they are. The family is
  `@login_required_if_no_ano`: 39 across 5 modules at the 0.6.26 merge-base
  (web 24, editbooks 8, search 3, shelf 2, basic 2), 37 of them still
  upstream-side at smallscope HEAD (the advsearch purge left search with 1),
  plus the fork's own 5 across 5 new modules: 42 across 10 in total
  (39 - 2 + 5). `admin.py` carries none of the family: its 94 route
  protections (48 `@user_login_required` plus 46 `@admin_required`) ride
  upstream's wrapper decorators, and the `before_request` satisfies those
  the same way.

### 11.2 Mechanism

`cps/single_user.py` registers a `before_request` that authenticates the owner
whenever `current_user` is anonymous. The decorators then pass trivially,
because the request is always authenticated.

This is chosen over deleting the auth layer for one reason: §3 requires the
fork to stay rebase-friendly onto upstream tags, and touching the decorators
(39 across 5 upstream modules at the 0.6.26 base, 42 across 10 at HEAD
counting the fork's own five, §11.1) would make every future rebase a merge
conflict. Deleting `single_user.py` restores stock behaviour exactly.

### 11.3 Exposure

The server binds **`0.0.0.0`**, so the instance is reachable from any device
on the local network (`192.168.2.41:8083`). Since §11.1 removes
authentication entirely, this means **anything on the network can read and
download the whole library and reach the admin configuration pane**.

That is a deliberate decision, recorded here so it is never mistaken for an
oversight. The control is not the bind address: it is that the server is run
only in environments Brandon trusts, and is not left running otherwise. The
threat model is a home network under his control, not a shared or hostile one.

Revision history, because this clause has flipped once already: Phase 7 bound
`127.0.0.1` on exactly the reasoning above. It was rebound on 2026-07-24 for
phone access, with the exposure understood and accepted. If the instance ever
needs to run somewhere untrusted, the honest fixes are reinstating
authentication (delete `cps/single_user.py`) or fronting it with an
authenticating reverse proxy. Do not simply hope the network is friendly.

Decision, 2026-09-11 (the September homelab plan made this clause due): the
LAN-trust posture stands. No authentication ships and nothing changes about
the bind; the sealing release hardened the surface the seal never met
(§6.2's Phase 13 list) rather than re-opening the auth question. The one
condition repeats itself: this posture is a LAN posture. If the instance
ever leaves Brandon's own network, this clause is the one to reopen, and
§6.2's seals are hardening, not a substitute for authentication.

This clause also carried §4.4's font exception, which was licensed by the
localhost binding. That exception survives on narrower ground, stated once in
§4.4: keep the two in step if this clause ever flips again.

## 12. Statistics

Two surfaces, both computed from `metadata.db` under the §7 read-only
guarantee: a compact readout strip on the front page, and a full `/statistics`
page.

### 12.1 What is worth showing

Measured against the real library (12,329 books, 2027-01-01) rather than
assumed. An axis with a real distribution gets a chart. A degenerate axis gets a
one-line readout, because a chart of a 99%/1% split looks broken.

| Part of the page | What it holds |
| --- | --- |
| Headline | Books, pages, authors, series, publishers, disk space |
| The unread pile | Years to read it at 50 pages a day, and at the pace of the dated finishes |
| Readouts | Status (99% To Read), rated (1.2%), source, languages (99.7% English), identifier coverage, acquisition span |
| Arrivals | A calendar for each of the last three years with arrivals; hour totals over an hour-by-weekday grid |
| Publication | One column per year from 1900; centuries before that; the oldest works; the twelve largest genres by period |
| The shelves | LCC classes A to Z and the largest subclasses; page lengths; genres; formats by count and by disk space |
| People and series | Authors, translators, largest series, series missing one number, publishers, record holders |

The figures are a snapshot. They justify the split between charts and readouts
and are not fixtures.

Rules for the numbers:

- **Local time.** Calibre stores timestamps in UTC, with or without the offset
  written out, and reads a bare one as UTC. Every arrival figure converts to the
  server's local time. cquarry's `date:` search counts UTC days, so calendar
  days carry no link: the two would disagree.
- **A linked row finds exactly the books it counts.** A metric attaches a search
  only where the search returns that count. The fork tests check every one.
- **Nothing is silently dropped.** Books with no publication date (Calibre's
  year 101) are left out of the timeline, and everything dated is in it. Page
  counts belonging to deleted books are ignored.
- **Calendar steps split the active days into fifths,** because the busiest day
  is hundreds of times a quiet one. The legend states each range. Everywhere
  else a step is a share of that chart's maximum, or of the row's for genres.
- **Two figures rest on stated assumptions:** 50 pages a day, and a leaf 0.1 mm
  thick for the metres of shelf. Both are constants in `cps/stats.py`. No pace is
  given with under a year of finish dates.

### 12.2 Rendering

Hand-rolled CSS bars and grids. No charting dependency, matching the
"stdlib-lean, no framework" posture of the rest of the portfolio. Every chart
obeys the §4.3 ramp rule: sequential gold for magnitude, position and direct
labels for identity, never colour alone.

Cells too small to label carry their reading in `data-tip`. `stats.js` shows it
in the line above the chart on hover, focus or tap, instead of a floating box.
The page is complete without the script. The heat grids are real tables, and
the calendar has a hidden list of monthly totals, so a screen reader gets the
numbers too.

### 12.3 Boundary

`cps/stats.py` holds headless metric functions returning plain data; the
template renders them. No metric function prints, formats, or knows about HTML.
A row names its destination as an entity id, a category or a search query, and
the template builds the address. `cps/lcc.py` holds the classification names.

cquarry's `modes/stats.py` is **not** reused: it prints ANSI to stdout and is
presentation-coupled. The queries here are written fresh and credit that
lineage. Series gaps come from cquarry through `cps/series_info.py`, and custom
columns through its `load_custom_column()`. If a fourth consumer of library
metrics appears, extracting a headless metrics layer becomes the right call;
three is the point at which it gets raised, not acted on.

## 13. Search parity

### 13.1 The problem

calibre-web's simple search has no expression grammar. `search_query` in
`cps/db.py` lowercases the term and hands it to FTS5 as a phrase, so every
Calibre-style query is matched as literal text and returns nothing. Measured
against the live library:

| Query | calibre-web | cquarry |
| --- | --- | --- |
| `King` | 61 | 3180 |
| `author:"King"` | **0** | 55 |
| `title:Dune` | **0** | 11 |
| `tags:Fic.Fantasy` | **0** | 1368 |
| `rating:>=4` | **0** | 130 |
| `author:King AND title:Tower` | **0** | 1 |

Verified after the change: every row inverted and now matches cquarry
exactly. `King` 3180, `author:"King"` 55, `title:Dune` 11,
`tags:Fic.Fantasy` 1368, `rating:>=4` 130, `author:King AND title:Tower` 1,
and `#audience:Rin` 244.

Those figures date from 2026-07, at 7,257 books. On 2027-01-01, at 12,329 books,
the same queries return 4095, 100, 12, 2186, 133, 1 and 377.

### 13.2 The contract

The search bar evaluates through cquarry's `SearchEngine`, the same engine §8
already uses for wing expressions. Field prefixes, boolean logic, grouping,
hierarchical tags, and `vl:` references all behave as they do in Calibre and in
cquarry, including cquarry's documented deviations (stdlib `re`, `unicodedata`
rather than ICU, anchored `tags:`).

A bare term keeps Calibre's semantics: substring across title, authors,
author_sort, series, publisher, tags, and comments. This is why `King` returned
3180 rather than 61; it matches "sorcerer-**king**" and equally "ma**king**"
and "as**king**" inside comments. That breadth is Calibre-faithful and is
accepted as the cost of parity.

Custom columns use Calibre's `#label` syntax and the label is
case-insensitive, so `#audience:Rin`, `#Audience:Rin` and `#audience:"Rin"`
are equivalent. Single quotes are **not** Calibre syntax: its tokenizer
recognizes only `"` (`search_query_parser.py:158`), so `#Audience:'Rin'`
searches for those literal characters and finds nothing. That is parity, not
a defect.

A malformed query is a user error, not a 500: the parse failure is caught and
the grammar's own message is shown in place of results.

One deliberate deviation from blind parity, adopted with cquarry 2.17.2's
opt-in guard (fork 0.6.51, VirInvictus/cquarry#169): a quoted `~` pattern
whose unbounded quantifier nests inside another unbounded quantifier is
refused before matching and answered as the malformed-query case above,
on every route that resolves through the bar (`/search`, `/basic`,
`/opds/search`). The engine's regex match holds the GIL, so such a
pattern could stall every request thread for the length of the match,
and no in-process timeout can cut it short; the bar's terms are
untrusted request input, so the bar opts into the screen. Since cquarry
2.19.2 (fork 0.6.54) the screen also covers what the bar reaches by
reference: a saved-search or wing body named through `search:"Name"` /
`vl:"Name"` is screened as it is expanded. The sidebar's own evaluation of
those bodies (`cps/wings.py`, `cps/saved_searches.py`; §8) stays unscreened,
deliberately, because they are owner-authored in Calibre desktop and
nothing over HTTP can write one. Ordinary
regex searches, including grouped alternations such as
`tags:"~(Fantasy|SciFi)"`, resolve untouched.

### 13.2a Advanced search is removed

`/advsearch` answers 404 and its navbar link and palette entry are gone. Its
form built SQLAlchemy filters directly, with `ilike` substring semantics that
disagree with the engine above, most visibly on tags where the engine anchors
the hierarchy. Two grammars answering the same question differently is worse
than one, and the bar subsumes the form: nothing it could express is lost,
while `tags:Fic.Fantasy AND rating:>=4 AND #audience:Rin` was never
expressible in it.

### 13.3 Consequence for the cquarry dependency

This makes the search bar, not just wing evaluation, depend on cquarry. Per the
project rule, that deepening is recorded here rather than passed over: cquarry
is now load-bearing for the primary user-facing interaction. It remains a
single pinned install in the deployment venv and the only approved
dependency.

## 14. Non-goals

- No writes to `metadata.db`, ever (section 7).
- No Kobo/KOReader sync, no email/send-to-device, no uploads, no web
  metadata editing, no shelves, no public registration.
- No multi-library support; this is purpose-built for one library.
- No upstreaming pressure: patches are shaped for this instance first.
  Anything genuinely general (enum read-column support) may be offered
  upstream later, but that is opportunistic, not a goal.
