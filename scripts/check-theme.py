#!/usr/bin/env python3
r"""Guard the theme's contract (Carrel spec 4).

This repo holds no application code, so there is nothing to unit-test in the
classic sense. What is worth guarding is that the stylesheet and the logo
keep the promises spec 4 makes about them -- and that this guard itself
cannot be silently bypassed. `--selftest` feeds synthetic sheets, logos and
fork trees through the same check_sheet(), check_logo() and check_fork()
that the real run uses, reintroducing every bypass class and asserting
refusal; `just check` and CI run it before the real check, so the guard
verifies itself on every push.

  1. Every colour anywhere is one of the pinned Dragon palette hexes from
     spec 4.2 plus spec 4.3's gold ramp. The allowlist is pinned HERE, not
     derived from the sheet's `:root`: deriving it was a proven bypass
     (declaring `--evil: #ff0000` in :root legalized #ff0000 everywhere,
     Phase 13), and a rule before `:root` used to poison the extraction.
  2. Every colour the sheet's RULES use rides a `var()` token: a raw hex
     outside `:root` fails outright. The earlier version only failed hexes
     NOT declared in `:root`, so a hand-picked hex already sitting in the
     palette could be hardcoded mid-file and pass (docstring said
     "nobody hand-picks a hex mid-file"; the code did not enforce it). A
     rule nested inside `:root` counts as outside it.
  3. `--serif` leads with "EB Garamond Absinthe" and, symmetrically,
     `--mono` leads with "JetBrains Mono". Plain "EB Garamond" resolves to
     Söhne on Brandon's machine, a sans, which quietly turns the reading
     room into a sans-serif one (spec 4.4). The same wrong-lead failure
     shape is one paste-away on the mono stack, so both stacks are pinned.
     EVERY declaration of either token is checked: only the first used to
     be, so a later override passed.
  4. No rule targets caliBlur, in any letter case. Phase 8 made the sheet standalone over stock
     templates and `config_theme` is 0; a caliBlur selector means someone is
     writing against a stylesheet that is not loaded (spec 4.1, 4.7).
  5. `logo.svg` is palette-closed. This one was added on 2026-08-09, after
     the logo was found carrying Wave's #658594 for a year: the check had
     only ever looked at the CSS, so the other colour-bearing asset in the
     repo was unguarded.
  6. Colours written in non-hex notations are refused: rgb()/rgba()/hsl()/
     hsla(), the modern painting functions hwb()/lab()/lch()/oklab()/
     oklch()/color()/color-mix()/light-dark()/device-cmyk(), and the FULL
     CSS named-colour set (148 names; a curated wordlist used to let
     whitesmoke, gainsboro or tomato sail through). rgb()/hsl() and named
     colours pass a narrow regex untouched; the generator era already fell
     into this trap once (spec 4.7), and Phase 13 proved it again against
     this script.
  7. When the sibling fork checkout exists, its vendored
     `cps/static/css/kanagawa-dragon.css` is byte-identical to the canonical
     sheet, and its `cps/static/icon.svg` to `logo.svg` (Phase 13: the derivatives kept rendering
     the pre-fix Wave artwork because nothing regenerated them; `just
     sync-logo` is the recipe). When the render tools exist too, the other
     two derivatives -- icon.png and favicon.ico, the exact files the
     incident lived in -- are re-rendered from logo.svg and byte-compared.
     The render check skips with a printed note when rsvg-convert/magick
     are absent (as on CI); the two byte-diffs always run. CI enforces them
     on pushes and pull requests alike, so a theme or logo change is pushed
     to the fork first.
  8. Structural sanity: braces balance; the `:root` block is extracted by
     brace-matching, not by stopping at the first `}` (a nested brace used
     to silently truncate the block); and every `var(--token)` the sheet
     references resolves to a token declared in `:root`. This is the
     "guard green, page unstyled" class of failure.
  9. The pinned text/ground pairs clear WCAG AA (4.5:1), computed from the
     hexes `:root` declares. The pairs are a curated list of information-
     carrying text, not every colour/background combination: black6 is
     legal for decoration at 2.92:1 and must not fail here. Membership in
     the palette says nothing about legibility, which is how two detail-page
     readouts outlived the 2026-09-02 contrast sweep (Carrel #24, #31).

Boundary notes, so the next hardening does not re-derive them:
  - The hex regex requires 3+ hex digits and NO trailing identifier
    character. That guard is why the id selectors `#decription` (upstream's
    misspelling, live in three templates) and `#dec-row` are not read as the
    colour `#dec`, while over-long tokens like `#1816161816` still match whole and fail
    the palette closure. A `{3,8}\b` pattern refused to match a 9+-digit
    token at all, which is the escape this replaced.
  - The named-colour pattern is whole-token with `(?<![\w-])` / `(?![\w-])`,
    so `white-space`, `grayscale` and `--kngw-gray3` never fire.
  - `:root` declares the working subset of the pin: 24 tokens deployed of
    the 31 pinned here; the seven undeclared (samuraiRed, roninYellow,
    dragonGreen2, dragonAqua, dragonTeal, dragonPink, dragonViolet) have
    no use in the sheet yet. The pin does not follow the sheet; the sheet
    follows the pin.
  - The fork checkout can be pointed anywhere with CARREL_FORK (CI uses this
    to check the fork out beside this repo). A CARREL_FORK that does not
    exist is a failure, because someone asked for the check; a missing
    default sibling is only a note.
  - Comments are blanked, not deleted, so every offset in the stripped text
    still maps to its line in the original file.

Run it with `just check`; CI runs this same file (selftest first), so the
two cannot drift. Exits non-zero and prints one FAIL line per problem, with
line numbers wherever a problem has a place in the file.
"""

import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHEET = ROOT / "theme" / "kanagawa-dragon.css"
LOGO = ROOT / "logo.svg"
DEFAULT_FORK = ROOT.parent / "Carrel-calibre-web"

SERIF_LEAD = '"EB Garamond Absinthe"'
MONO_LEAD = '"JetBrains Mono"'

# Text that carries information, and the ground it sits on (spec 4.2, 4.3).
AA_RATIO = 4.5
AA_PAIRS = (
    ("--kngw-white", "--kngw-black1"),
    ("--kngw-old-white", "--kngw-black1"),
    ("--kngw-gray3", "--kngw-black1"),
    ("--kngw-black0", "--kngw-red"),
    ("--gold-4", "--kngw-black1"),
    ("--gold-5", "--kngw-black1"),
)

# Spec 4.2's table plus spec 4.3's gold ramp (gold 5 is dragonYellow). The
# spelling is pinned from the spec, not scraped from the sheet.
PALETTE = frozenset(
    h.lower()
    for h in (
        "#0d0c0c", "#12120f", "#1d1c19", "#181616", "#282727", "#393836",
        "#625e5a", "#c5c9c5", "#c8c093", "#dcd7ba",
        "#a6a69c", "#9e9b93", "#7a8382",
        "#b6927b", "#b98d7b", "#c4b28a", "#c4746e", "#87a987", "#8a9a7b",
        "#8ba4b0", "#8ea4a2", "#949fb5", "#a292a3", "#8992a7", "#737c73",
        "#e82424", "#ff9e3b",
        "#3a3222", "#5d5039", "#8a7853", "#a89571",
    )
)

# The complete CSS Color Module Level 4 named-colour set: 148 keywords,
# gray/grey pairs included, rebeccapurple included.
CSS_NAMED_COLORS = (
    "aliceblue", "antiquewhite", "aqua", "aquamarine", "azure", "beige",
    "bisque", "black", "blanchedalmond", "blue", "blueviolet", "brown",
    "burlywood", "cadetblue", "chartreuse", "chocolate", "coral",
    "cornflowerblue", "cornsilk", "crimson", "cyan", "darkblue", "darkcyan",
    "darkgoldenrod", "darkgray", "darkgreen", "darkgrey", "darkkhaki",
    "darkmagenta", "darkolivegreen", "darkorange", "darkorchid", "darkred",
    "darksalmon", "darkseagreen", "darkslateblue", "darkslategray",
    "darkslategrey", "darkturquoise", "darkviolet", "deeppink",
    "deepskyblue", "dimgray", "dimgrey", "dodgerblue", "firebrick",
    "floralwhite", "forestgreen", "fuchsia", "gainsboro", "ghostwhite",
    "gold", "goldenrod", "gray", "green", "greenyellow", "grey",
    "honeydew", "hotpink", "indianred", "indigo", "ivory", "khaki",
    "lavender", "lavenderblush", "lawngreen", "lemonchiffon", "lightblue",
    "lightcoral", "lightcyan", "lightgoldenrodyellow", "lightgray",
    "lightgreen", "lightgrey", "lightpink", "lightsalmon", "lightseagreen",
    "lightskyblue", "lightslategray", "lightslategrey", "lightsteelblue",
    "lightyellow", "lime", "limegreen", "linen", "magenta", "maroon",
    "mediumaquamarine", "mediumblue", "mediumorchid", "mediumpurple",
    "mediumseagreen", "mediumslateblue", "mediumspringgreen",
    "mediumturquoise", "mediumvioletred", "midnightblue", "mintcream",
    "mistyrose", "moccasin", "navajowhite", "navy", "oldlace", "olive",
    "olivedrab", "orange", "orangered", "orchid", "palegoldenrod",
    "palegreen", "paleturquoise", "palevioletred", "papayawhip",
    "peachpuff", "peru", "pink", "plum", "powderblue", "purple",
    "rebeccapurple", "red", "rosybrown", "royalblue", "saddlebrown",
    "salmon", "sandybrown", "seagreen", "seashell", "sienna", "silver",
    "skyblue", "slateblue", "slategray", "slategrey", "snow",
    "springgreen", "steelblue", "tan", "teal", "thistle", "tomato",
    "turquoise", "violet", "wheat", "white", "whitesmoke", "yellow",
    "yellowgreen",
)

# A colour token: '#' + 3 or more hex digits, and no identifier character
# after the hex run ends. See the boundary notes in the docstring.
HEX = re.compile(r"#[0-9a-fA-F]{3,}(?![\w-])")

# Functional notations. hwb()/lab()/lch()/oklab()/oklch()/color()/
# color-mix()/light-dark() paint in every current browser and all passed a
# rgb/hsl-only regex untouched.
FUNC_COLOR = re.compile(
    r"\b(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|color(?:-mix)?|"
    r"device-cmyk|light-dark)\s*\(",
    re.IGNORECASE,
)

# Whole tokens only: the lookalikes must not fire inside --kngw-black3,
# white-space, or grayscale. `transparent` and `currentColor` are legal.
NAMED_COLOR = re.compile(
    r"(?<![\w-])(" + "|".join(CSS_NAMED_COLORS) + r")(?![\w-])",
    re.IGNORECASE,
)

# Function names are case-insensitive in CSS and may be padded inside the
# parenthesis; the token name itself is case-sensitive.
VAR_REF = re.compile(r"\bvar\(\s*(--[\w-]+)", re.IGNORECASE)

CALIBLUR = re.compile(r"caliblur", re.IGNORECASE)


def _blank(text):
    """Spaces for everything but newlines, so offsets and lines survive."""
    return re.sub(r"[^\n]", " ", text)


def strip_css_comments(text):
    return re.sub(r"/\*.*?\*/", lambda m: _blank(m.group(0)), text, flags=re.S)


def strip_xml_comments(text):
    return re.sub(r"<!--.*?-->", lambda m: _blank(m.group(0)), text, flags=re.S)


def find_tokens(pattern, text, group=0):
    """{token: [1-based lines]} for every match, tokens lower-cased."""
    found = {}
    for m in pattern.finditer(text):
        line = text.count("\n", 0, m.start()) + 1
        lines = found.setdefault(m.group(group).strip().lower(), [])
        if line not in lines:
            lines.append(line)
    return found


def located(found):
    """'#ff0000 (line 3), #fff (lines 4, 9)' from a find_tokens() dict."""
    return ", ".join(
        "%s (line%s %s)"
        % (token, "s" if len(lines) > 1 else "", ", ".join(map(str, lines)))
        for token, lines in sorted(found.items())
    )


def off_palette(text):
    return {h: at for h, at in find_tokens(HEX, text).items() if h not in PALETTE}


def color_problems(label, text_without_comments):
    """Off-palette or non-hex notation in one asset's comment-free text."""
    problems = []
    stray = off_palette(text_without_comments)
    if stray:
        problems.append("%s uses off-palette colours: %s" % (label, located(stray)))
    funcs = find_tokens(FUNC_COLOR, text_without_comments)
    if funcs:
        problems.append(
            "%s uses non-hex functional colour: %s" % (label, located(funcs))
        )
    named = find_tokens(NAMED_COLOR, text_without_comments)
    if named:
        problems.append(
            "%s uses CSS named colours (hex only): %s" % (label, located(named))
        )
    return problems


def split_root(css):
    """(status, :root's own declarations, everything else).

    Status is "ok", "missing" or "unclosed". Both texts are the full length
    of `css` with the other half blanked, so line numbers stay true in each.
    The walk matches braces: stopping at the first `}` used to truncate the
    block silently. A rule nested inside :root belongs to "everything else".
    """
    m = re.search(r":root\s*\{", css)
    if not m:
        return "missing", _blank(css), css
    depth = 0
    own = []
    for i in range(m.end() - 1, len(css)):
        if css[i] == "{":
            depth += 1
        elif css[i] == "}":
            depth -= 1
            if depth == 0:
                break
        elif depth == 1:
            own.append(i)
    else:
        return "unclosed", _blank(css), css
    body, rest = list(_blank(css)), list(css)
    for i in own:
        if css[i] != "\n":
            body[i], rest[i] = css[i], " "
    return "ok", "".join(body), "".join(rest)


def brace_problems(css):
    if css.count("{") != css.count("}"):
        return [
            "unbalanced braces (%d open, %d close); the sheet may be malformed"
            % (css.count("{"), css.count("}"))
        ]
    return []


def stack_problems(css):
    """Every declaration of both font stacks leads with the exact family."""
    problems = []
    for token, lead in (("--serif", SERIF_LEAD), ("--mono", MONO_LEAD)):
        declared = list(
            re.finditer(r"(?<![\w-])" + re.escape(token) + r"\s*:([^;}]*)", css)
        )
        if not declared:
            problems.append("no %s stack declared" % token)
        for m in declared:
            if not m.group(1).strip().startswith(lead):
                problems.append(
                    "%s must lead with %s (line %d)"
                    % (token, lead, css.count("\n", 0, m.start()) + 1)
                )
    return problems


def var_problems(root_body, whole_css):
    """Every var(--token) referenced must be declared in :root."""
    declared = set(re.findall(r"(--[\w-]+)\s*:", root_body))
    undefined = {}
    for m in VAR_REF.finditer(whole_css):
        if m.group(1) not in declared:
            line = whole_css.count("\n", 0, m.start()) + 1
            lines = undefined.setdefault(m.group(1), [])
            if line not in lines:
                lines.append(line)
    if undefined:
        return ["var() references undeclared tokens: %s" % located(undefined)]
    return []


def contrast_ratio(one, two):
    """WCAG 2.1 contrast between two #rrggbb colours."""
    def luminance(hexcolour):
        channels = [int(hexcolour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = (
            c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
            for c in channels
        )
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    light, dark = sorted((luminance(one), luminance(two)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def contrast_problems(root_body):
    """Guarantee 9: every pinned text/ground pair clears AA."""
    declared = dict(re.findall(r"(--[\w-]+)\s*:\s*(#[0-9a-fA-F]{6})(?![\w-])", root_body))
    problems = []
    for text, ground in AA_PAIRS:
        missing = [t for t in (text, ground) if t not in declared]
        if missing:
            problems.append(
                "contrast pair %s on %s: :root has no hex for %s"
                % (text, ground, ", ".join(missing))
            )
            continue
        ratio = contrast_ratio(declared[text], declared[ground])
        if ratio < AA_RATIO:
            problems.append(
                "%s on %s is %.2f:1, below the %.1f:1 AA floor"
                % (text, ground, ratio, AA_RATIO)
            )
    return problems


def raw_hex_problems(rules):
    """Guarantee 2: no raw hex anywhere outside :root, declared or not."""
    found = find_tokens(HEX, rules)
    if found:
        return ["raw hex outside :root (use a var() token): %s" % located(found)]
    return []


def check_sheet(raw_css):
    """Every stylesheet guarantee, over the raw text of one sheet."""
    # Strip comments first: the header and several notes legitimately discuss
    # caliBlur, rgb(), and retired hexes in prose; only real rules are checked.
    css = strip_css_comments(raw_css)
    problems = brace_problems(css)

    status, root_body, rules = split_root(css)
    if status == "missing":
        problems.append("no :root block found")
    elif status == "unclosed":
        problems.append("the :root block does not close; extraction refused to guess")
    else:
        unknown = off_palette(root_body)
        if unknown:
            problems.append(
                ":root declares colours outside the spec palette: %s" % located(unknown)
            )
        problems.extend(raw_hex_problems(rules))
        problems.extend(var_problems(root_body, css))
        problems.extend(contrast_problems(root_body))

    # The sheet as a whole (rules and :root together) stays inside the
    # pinned spec palette, in hex notation only.
    problems.extend(color_problems("the sheet", css))
    problems.extend(stack_problems(css))

    blur = find_tokens(CALIBLUR, css)
    if blur:
        problems.append(
            "a rule still targets caliBlur; the sheet is meant to be standalone: %s"
            % located(blur)
        )
    return problems


def check_logo(raw_svg):
    return color_problems("logo.svg", strip_xml_comments(raw_svg))


def resolve_fork(environ):
    """(fork path, whether the caller named it with CARREL_FORK)."""
    named = environ.get("CARREL_FORK")
    return (pathlib.Path(named), True) if named else (DEFAULT_FORK, False)


def check_fork(sheet, logo, fork, fork_explicit=False):
    """The fork's copies against their canonical files (guarantee 7).

    Returns (problems, notes, verified), where verified names what was
    actually compared and matched.
    """
    problems, notes, verified = [], [], []
    if not fork.exists():
        if fork_explicit:
            problems.append("CARREL_FORK points at %s, which does not exist" % fork)
        else:
            notes.append("no sibling fork checkout; the fork checks did not run")
        return problems, notes, verified

    static = fork / "cps" / "static"
    for canonical, rel, recipe in (
        (sheet, "css/kanagawa-dragon.css", "just sync-theme"),
        (logo, "icon.svg", "just sync-logo"),
    ):
        live = static / rel
        if not live.exists():
            problems.append("the fork checkout exists but cps/static/%s is missing" % rel)
        elif live.read_bytes() != canonical.read_bytes():
            problems.append(
                "the fork's %s differs from %s; run %s" % (rel, canonical.name, recipe)
            )
        else:
            verified.append("fork %s identical" % rel)

    rsvg = shutil.which("rsvg-convert")
    magick = shutil.which("magick")
    if not (rsvg and magick):
        notes.append(
            "rsvg-convert/magick not found; icon.png/favicon.ico renders not verified"
        )
        return problems, notes, verified

    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        png, ico = td / "icon.png", td / "favicon.ico"
        try:
            subprocess.run(
                [rsvg, "-w", "256", "-h", "256", str(logo), "-o", str(png)],
                check=True, capture_output=True,
            )
            subprocess.run(
                [magick, "-background", "none", "-define",
                 "icon:auto-resize=16,32,48", str(logo), str(ico)],
                check=True, capture_output=True,
            )
        except subprocess.CalledProcessError as exc:
            problems.append(
                "re-rendering the logo derivatives failed: %s"
                % exc.stderr.decode(errors="replace").strip()
            )
            return problems, notes, verified
        for rendered in (png, ico):
            live = static / rendered.name
            if not live.exists():
                problems.append(
                    "the fork checkout exists but %s is missing; run just sync-logo"
                    % rendered.name
                )
            elif live.read_bytes() != rendered.read_bytes():
                problems.append(
                    "the fork's %s differs from a fresh render of logo.svg; run just sync-logo"
                    % rendered.name
                )
            else:
                verified.append("fork %s matches a fresh render" % rendered.name)
    return problems, notes, verified


# A minimal sheet that satisfies every guarantee. The selftest breaks it one
# way at a time and runs the result through the real check_sheet().
GOOD_SHEET = """/* caliBlur, rgb() and #658594 are fine
   in a comment */
:root {
    --ink: #c5c9c5;
    --kngw-black0: #0d0c0c; --kngw-black1: #12120f;
    --kngw-white: #c5c9c5; --kngw-old-white: #c8c093;
    --kngw-gray3: #7a8382; --kngw-red: #c4746e;
    --gold-4: #a89571; --gold-5: #c4b28a;
    --serif: "EB Garamond Absinthe", serif;
    --mono: "JetBrains Mono", monospace;
}
p { color: var(--ink); }
"""
GOOD_LOGO = '<svg><!-- was #658594,\nonce --><path fill="#8ba4b0"/></svg>\n'


def selftest():
    """Reintroduce every bypass class; assert the guard refuses each."""
    checks = []

    def expect(name, got, *wanted):
        """Some single problem line carries every wanted substring."""
        ok = any(all(w in line for w in wanted) for line in got)
        checks.append((name, ok, "; ".join(got)))

    def expect_clean(name, got):
        checks.append((name, got == [], "; ".join(got)))

    def with_rule(rule):
        return check_sheet(GOOD_SHEET + rule + "\n")

    def with_root(extra):
        return check_sheet(GOOD_SHEET.replace("--ink:", extra + " --ink:", 1))

    expect_clean("the good sheet is clean", check_sheet(GOOD_SHEET))

    # Contrast: known ratios (spec 4.3's table), then a palette-legal colour
    # too dim for its pair, on either side, and a pair with no colour at all.
    for one, two, want in (
        ("#000000", "#ffffff", 21.0), ("#8a7853", "#12120f", 4.37),
        ("#12120f", "#a89571", 6.44), ("#0d0c0c", "#c4746e", 5.65),
    ):
        got = contrast_ratio(one, two)
        checks.append(("contrast %s/%s" % (one, two), abs(got - want) < 0.005, "%.3f" % got))
    for token, good, dim in (
        ("--kngw-gray3", "#7a8382", "#625e5a"), ("--gold-4", "#a89571", "#8a7853"),
        ("--kngw-black1", "#12120f", "#393836"),
    ):
        expect(
            token + " too dim refused",
            check_sheet(GOOD_SHEET.replace("%s: %s" % (token, good), "%s: %s" % (token, dim))),
            token, "AA floor",
        )
    expect(
        "contrast pair without a colour refused",
        check_sheet(GOOD_SHEET.replace("--gold-5: #c4b28a;", "")), "contrast pair", "--gold-5",
    )

    # Notations: the old wordlist and the rgb/hsl-only regex let these through.
    for name in ("whitesmoke", "fuchsia", "gainsboro", "rebeccapurple"):
        expect(name + " refused", with_rule("a { color: %s; }" % name), "named", name)
    for func in (
        "oklch(55% 0.1 30)", "lab(50% 20 30)", "hwb(30 50% 50%)",
        "color-mix(in srgb, var(--ink), transparent)", "rgba(1,2,3,0.5)",
    ):
        expect(func + " refused", with_rule("a { color: %s; }" % func), "functional")
    expect_clean(
        "transparent/currentColor legal",
        with_rule("a { color: transparent; border-color: currentColor; }"),
    )
    expect_clean(
        "identifier lookalikes legal",
        with_rule("a { white-space: nowrap; font: grayscale; }"),
    )

    # Hexes: off-palette, over-long, and the id selectors that look like one.
    expect("off-palette hex refused", with_rule("a { color: #658594; }"), "off-palette", "#658594")
    expect("over-long hex refused", with_rule("a { color: #1816161816; }"), "off-palette")
    expect_clean("#decription is an id", with_rule("#decription { margin: 0; }"))
    expect_clean("#dec-row is an id", with_rule("#dec-row { margin: 0; }"))
    expect("off-palette token refused", with_root("--evil: #ff0000;"), ":root declares", "#ff0000")
    expect_clean("upper-case palette token legal", with_root("--b: #12120F;"))

    # Raw hex outside :root, even a palette hex, even one :root declares.
    expect("raw palette hex refused", with_rule("a { color: #c5c9c5; }"), "raw hex", "#c5c9c5")
    expect(
        "raw hex in a rule nested in :root refused",
        with_root("& .x { color: #181616; }"), "raw hex", "#181616",
    )
    expect(
        "raw hex in a second :root refused",
        with_rule(":root { --b: #181616; }"), "raw hex", "#181616",
    )

    # :root extraction. The nested block puts a `}` before --ink, so an
    # extractor that stops at the first one loses the rest of the tokens.
    expect_clean(":root survives a nested block", with_root("& .x { margin: 0; }"))
    missing = check_sheet("p { margin: 0; }")
    expect("missing :root named", missing, "no :root block found")
    unclosed = check_sheet(":root { --ink: #c5c9c5; p { margin: 0; }")
    expect("unclosed :root named", unclosed, "does not close")
    checks.append((
        "missing and unclosed :root are told apart",
        not any("does not close" in p for p in missing)
        and not any("no :root" in p for p in unclosed),
        "; ".join(missing + unclosed),
    ))
    expect("unbalanced braces refused", with_rule("p { margin: 0;"), "unbalanced")

    # var() resolution, in every spelling CSS accepts.
    for ref in ("var(--gone)", "var( --gone )", "VAR(--gone)", "var(\n--gone)"):
        expect(
            "%r refused" % ref,
            with_rule("a { color: %s; }" % ref), "undeclared", "--gone",
        )

    # Stack leads: wrong, missing, and overridden later.
    for token, bad in (("--serif", '"EB Garamond", serif'), ("--mono", '"Courier New", monospace')):
        good = re.search(re.escape(token) + r":[^;]*;", GOOD_SHEET).group(0)
        expect(
            token + " wrong lead refused",
            check_sheet(GOOD_SHEET.replace(good, "%s: %s;" % (token, bad))),
            token + " must lead",
        )
        expect(
            token + " missing refused",
            check_sheet(GOOD_SHEET.replace(good, "")), "no %s stack" % token,
        )
        expect(
            token + " later override refused",
            with_rule("body { %s: %s }" % (token, bad)), token + " must lead",
        )

    for spelling in ("caliBlur", "caliblur", "CALIBLUR"):
        expect(spelling + " refused", with_rule(".%s { margin: 0; }" % spelling), "caliBlur;")

    # Line numbers survive the multi-line comment at the top of GOOD_SHEET.
    at = "line %d)" % (GOOD_SHEET.count("\n") + 2)
    for name, rule in (
        ("off-palette", "\na { color: #658594; }"),
        ("raw hex", "\na { color: #181616; }"),
        ("named", "\na { color: tomato; }"),
        ("functional", "\na { color: rgb(1,2,3); }"),
        ("undeclared", "\na { color: var(--gone); }"),
        ("caliBlur;", "\n.caliBlur { margin: 0; }"),
        ("--mono must lead", "\na { --mono: monospace; }"),
    ):
        expect("line number: " + name, with_rule(rule), name, at)
    expect("line number inside :root", with_root("--evil: #ff0000;"), ":root declares", "line 4)")
    first = GOOD_SHEET.count("\n") + 1
    expect(
        "repeats share one entry",
        with_rule("a { color: #658594; }\nb { color: #658594; }"),
        "#658594 (lines %d, %d)" % (first, first + 1),
    )

    # The logo.
    expect_clean("the good logo is clean, comment and all", check_logo(GOOD_LOGO))
    expect(
        "off-palette logo refused, with its line",
        check_logo(GOOD_LOGO.replace("#8ba4b0", "#658594")), "logo.svg", "#658594 (line 2)",
    )

    # The fork's copies, in a throwaway tree. Renders are not asserted: they
    # depend on tools CI does not have.
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        sheet, logo, fork = td / "kanagawa-dragon.css", td / "logo.svg", td / "fork"
        sheet.write_text(GOOD_SHEET, encoding="utf-8")
        logo.write_text(GOOD_LOGO, encoding="utf-8")

        problems, notes, _ = check_fork(sheet, logo, fork)
        checks.append(("absent default fork is a note", not problems and len(notes) == 1, ""))
        problems, _, _ = check_fork(sheet, logo, fork, fork_explicit=True)
        expect("absent CARREL_FORK refused", problems, "CARREL_FORK", "does not exist")

        static = fork / "cps" / "static"
        (static / "css").mkdir(parents=True)
        problems, _, _ = check_fork(sheet, logo, fork)
        expect("missing vendored sheet refused", problems, "css/kanagawa-dragon.css is missing")
        expect("missing icon.svg refused", problems, "icon.svg is missing")

        vendored, icon = static / "css" / "kanagawa-dragon.css", static / "icon.svg"
        vendored.write_bytes(sheet.read_bytes())
        icon.write_bytes(logo.read_bytes())
        _, _, verified = check_fork(sheet, logo, fork)
        checks.append((
            "identical copies pass",
            verified[:2] == ["fork css/kanagawa-dragon.css identical", "fork icon.svg identical"],
            "; ".join(verified),
        ))
        vendored.write_text(GOOD_SHEET + "/* hand edit */\n", encoding="utf-8")
        icon.write_text(GOOD_LOGO + "\n", encoding="utf-8")
        problems, _, _ = check_fork(sheet, logo, fork)
        expect("drifted sheet refused", problems, "css/kanagawa-dragon.css differs", "just sync-theme")
        expect("drifted icon.svg refused", problems, "icon.svg differs", "just sync-logo")

    checks.append((
        "CARREL_FORK is explicit, its absence is not",
        resolve_fork({"CARREL_FORK": "/x"}) == (pathlib.Path("/x"), True)
        and resolve_fork({}) == (DEFAULT_FORK, False),
        "",
    ))

    failed = [(name, detail) for name, ok, detail in checks if not ok]
    for name, detail in failed:
        print("SELFTEST FAIL: %s%s" % (name, (" [" + detail + "]") if detail else ""))
    if failed:
        print("selftest: %d of %d checks failed" % (len(failed), len(checks)))
        return 1
    print("selftest: %d checks passed, guards verified" % len(checks))
    return 0


def main() -> int:
    fork, fork_explicit = resolve_fork(os.environ)
    fails = check_sheet(SHEET.read_text(encoding="utf-8"))
    fails += check_logo(LOGO.read_text(encoding="utf-8"))
    fork_problems, notes, verified = check_fork(SHEET, LOGO, fork, fork_explicit)
    fails += fork_problems

    for f in fails:
        print("FAIL:", f)
    for n in notes:
        print("note:", n)
    if fails:
        return 1
    parts = [
        "%d palette hexes pinned" % len(PALETTE), "sheet and logo closed over them",
        "%d text pairs clear AA" % len(AA_PAIRS),
    ]
    print("OK: " + ", ".join(parts + verified))
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv[1:]:
        sys.exit(selftest())
    sys.exit(main())
