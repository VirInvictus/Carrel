#!/usr/bin/env python3
"""Report sheet selectors that match nothing in the fork's DOM (and the
house-shaped reverse), Carrel spec 4.

Both past catches of this class were hand-made and are mechanically
findable: the `#description` selector that matched nothing (upstream spells
the element `#decription`), and the Bootstrap `.dropdown-menu` surface no
sheet rule touched (the last stock-white surface, themed 2026-09-15). This
script walks both directions and REPORTS; a lint run never gates (exit 0
always). Tune the allowlists against its output before anyone wires the lint
itself into `just check`; the bar for gating is zero unexplained findings on
the live tree. `--selftest` is the exception: it checks this script, not the
sheet, so it does exit non-zero, and `just check` and CI run it.

Coverage limits, stated so nobody trusts it past them:
  - Direction A (sheet -> DOM) scans for class and id tokens; a token is a
    hit if it appears anywhere in the fork's templates or Python (a loose
    universe by design: dynamically built names only need their stem
    present, e.g. `kngw-status-`).
  - Direction B (DOM -> sheet) only inspects clearly house-shaped class
    prefixes, because everything else in the templates is Bootstrap or
    stock calibre-web and deliberately unstyled here. A template class
    without a house prefix (the statistics template's bare `n`, at the
    time of writing) is invisible to it.

The fork is the sibling checkout, or wherever CARREL_FORK points (the same
variable check-theme.py honours). Without one there is nothing to compare,
and the script says so instead of calling every selector dead.
"""

import os
import pathlib
import re
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHEET = ROOT / "theme" / "kanagawa-dragon.css"
DEFAULT_FORK = ROOT.parent / "Carrel-calibre-web"

# Sheet classes/ids with no DOM hit are reported unless exempted here.
# Everything exempted is styled-as-framework or built dynamically.
TOKEN_ALLOWLIST = {
    # Bootstrap's icon font classes: the sheet styles the font-family and
    # colours, the templates only ever emit glyphicon-* dynamically.
    "glyphicon",
    "glyphicon-star",
    "glyphicon-star-empty",
    # The ramp steps arrive as `s{{ step }}` from statistics.html.
    "s1", "s2", "s3", "s4", "s5",
}

# Dynamic stems: the sheet styles the full set, templates build the name.
DYNAMIC_PREFIXES = (
    "kngw-status",  # kngw-status-{{ label }} on the detail page
)

# House-shaped prefixes for direction B: template classes that are OURS,
# so a house-prefixed class with no sheet rule is a real finding.
HOUSE_PREFIXES = (
    "kngw-", "cat-", "stat-", "hero-", "shelf-", "hour-", "ro-",
    "masthead", "series-held", "kn-sel", "syntax-", "search-error",
    "nav-head", "page-count", "reader-state",
)

# House-prefixed template classes that carry no rule on purpose.
UNSTYLED_ALLOWLIST = {
    "cat-label",   # the category row's text span; the row itself is styled
    "shelf-down",  # upstream's shelf-download page, sealed with the shelves
}


def sheet_tokens(raw_css):
    """Class and id tokens from the sheet's selector positions only."""
    css = re.sub(r"/\*.*?\*/", "", raw_css, flags=re.S)
    # Unwrap at-rules (@media ...) so their inner rules read as top-level.
    css = re.sub(r"@[a-zA-Z-]+[^{;]*\{", "", css)
    selectors = "".join(m.group(1) for m in re.finditer(r"([^{}]+)\{[^{}]*\}", css))
    classes = set(re.findall(r"\.([a-zA-Z][\w-]*)", selectors))
    ids = set(re.findall(r"#([a-zA-Z][\w-]*)", selectors))
    return classes, ids


def fork_universe(fork):
    """Every identifier-ish token under the fork's cps/, and the class
    attributes of each template."""
    words = set()
    class_attrs = {}
    token_shape = re.compile(r"^[a-zA-Z][\w-]*$")
    for p in (fork / "cps").rglob("*"):
        if p.suffix not in (".html", ".py", ".js") or not p.is_file():
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        words.update(re.findall(r"[a-zA-Z][\w-]*", text))
        if p.suffix == ".html":
            for m in re.findall(r'class="([^"]*)"', text):
                class_attrs.setdefault(p.name, set()).update(
                    t for t in m.split() if token_shape.match(t)
                )
    return words, class_attrs


def dead_selectors(classes, ids, words):
    """Direction A: sheet tokens the fork never mentions, as selectors."""
    return [
        mark + t
        for mark, tokens in ((".", classes), ("#", ids))
        for t in sorted(tokens)
        if t not in words
        and t not in TOKEN_ALLOWLIST
        and not t.startswith(DYNAMIC_PREFIXES)
    ]


def unstyled_house_classes(classes, class_attrs):
    """Direction B: (template, class) pairs of ours with no sheet rule.

    Checked against the sheet alone. The template's own tokens are always in
    the fork-wide word set, so testing against that can never report.
    """
    return [
        (name, c)
        for name in sorted(class_attrs)
        for c in sorted(class_attrs[name])
        if c.startswith(HOUSE_PREFIXES)
        and c not in classes
        and c not in UNSTYLED_ALLOWLIST
    ]


def report(raw_css, fork):
    """The lint's output, as lines."""
    if not (fork / "cps").is_dir():
        return ["note: no fork checkout at %s; nothing to compare" % fork]
    classes, ids = sheet_tokens(raw_css)
    words, class_attrs = fork_universe(fork)
    lines = [
        "sheet classes: %d, sheet ids: %d; fork tokens: %d"
        % (len(classes), len(ids), len(words))
    ]
    dead = dead_selectors(classes, ids, words)
    lines += ["REPORT: sheet selector %s has no hit in the fork tree" % s for s in dead]
    unstyled = unstyled_house_classes(classes, class_attrs)
    lines += [
        "REPORT: template %s carries house class .%s with no sheet rule" % pair
        for pair in unstyled
    ]
    if not dead:
        lines.append("no dead sheet selectors found")
    if not unstyled:
        lines.append("no unstyled house classes found")
    return lines


def selftest():
    css = (
        "/* .commented-out {} */\n"
        ".kngw-live { margin: 0; }\n"
        "@media (max-width: 1px) { .gone-class, #gone-id { margin: 0; } }\n"
        ".kngw-status-read, .glyphicon { margin: 0; }\n"
    )
    with tempfile.TemporaryDirectory() as td:
        fork = pathlib.Path(td) / "fork"
        absent = report(css, fork)
        templates = fork / "cps" / "templates"
        templates.mkdir(parents=True)
        (templates / "page.html").write_text(
            '<p class="kngw-live kngw-test-unstyled cat-label stock-thing">',
            encoding="utf-8",
        )
        lines = report(css, fork)
        (templates / "page.html").write_text(
            '<p class="kngw-live gone-class" id="gone-id">', encoding="utf-8"
        )
        clean = report(css, fork)

    found = [line for line in lines if line.startswith("REPORT")]
    checks = [
        ("an absent fork is one note, no reports",
         len(absent) == 1 and absent[0].startswith("note: no fork checkout")),
        ("a dead class is reported with a dot", any(" .gone-class " in x for x in found)),
        ("a dead id is reported with a hash", any(" #gone-id " in x for x in found)),
        ("an unstyled house class is reported",
         any("page.html" in x and ".kngw-test-unstyled " in x for x in found)),
        ("allowlisted, dynamic, stock and commented names stay quiet", len(found) == 3),
        ("a tree that meets the sheet is clean in both directions",
         clean[1:] == ["no dead sheet selectors found", "no unstyled house classes found"]),
    ]
    failed = [name for name, ok in checks if not ok]
    for name in failed:
        print("SELFTEST FAIL: %s [%s]" % (name, "; ".join(lines)))
    print("selftest: %d of %d linter checks passed" % (len(checks) - len(failed), len(checks)))
    return 1 if failed else 0


def main() -> int:
    fork = pathlib.Path(os.environ.get("CARREL_FORK") or DEFAULT_FORK)
    for line in report(SHEET.read_text(encoding="utf-8"), fork):
        print(line)
    print("report-only: exit code is always 0")
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv[1:]:
        sys.exit(selftest())
    sys.exit(main())
