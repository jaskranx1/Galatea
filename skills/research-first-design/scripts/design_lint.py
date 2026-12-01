#!/usr/bin/env python3
"""Heuristic scan of a UI codebase or prototype for "AI-generated design" tells.

Usage
  python3 design_lint.py PATH [PATH ...] [--json] [--max-per-rule N] [--strict]

Every finding is a prompt for review, not a verdict. Some patterns are right
for a particular product: keep those and write down why. Fix the rest.

Rules
  avoided-library       Lucide, Phosphor Icons, shadcn/ui, Radix UI, Base UI (the default-avoid
                        list) in package.json, components.json, imports or CDN links; ports and
                        derivatives are reported separately so you can ask the user
  emoji-icon            Emoji and pictographic symbols in UI code (often used as icons)
  purple-blue-gradient  Gradients mixing purple/violet with blue/indigo or pink (CSS or Tailwind)
  gradient-text         Gradient-filled text (background-clip: text, bg-clip-text)
  glass-blur            Backdrop blur used 3+ times (glassmorphism everywhere)
  radius-sprawl         More than 4 distinct corner-radius values
  shadow-sprawl         More than 4 distinct shadow values
  off-scale-spacing     Margin/padding/gap values that are off a 4px grid
  colour-sprawl         More than 16 distinct hard-coded colours outside token definitions
  oversized-heading     Very large text (>= 64px / 4rem, Tailwind text-7xl and up)
  filler-copy           Generic marketing phrases and placeholder text

Exit code: 0 (advisory). With --strict, 1 when anything is found.
"""

import argparse
import bisect
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from colorlib import NAMED_COLORS, parse_color, rgb_to_hsl, to_hex  # noqa: E402

CODE_EXT = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx",
            ".mjs", ".cjs", ".vue", ".svelte", ".astro", ".mdx"}
TEXT_EXT = CODE_EXT - {".css", ".scss", ".sass", ".less"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", "out", ".next", ".nuxt", ".svelte-kit", ".output",
             "coverage", "vendor", ".venv", "venv", "__pycache__", ".turbo", ".cache", "storybook-static",
             ".vercel", ".parcel-cache"}
MAX_BYTES = 1_500_000
TOKEN_FILE_HINT = re.compile(r"(tailwind\.config|tokens?|theme|palette|colou?rs?)\.", re.I)

RULE_NOTES = {
    "avoided-library": "Default-avoid list: Lucide, Phosphor Icons, shadcn/ui, Radix UI, Base UI. Use one only with the user's explicit approval; ask about ports and derivatives.",
    "emoji-icon": "Use one coherent icon family or purposeful custom SVGs (with accessible names) instead of emoji.",
    "purple-blue-gradient": "The default 'AI' gradient. Derive colour from brand and research; keep gradients only where they carry meaning.",
    "gradient-text": "Gradient-filled headings are a common generated-UI tell and often fail contrast.",
    "glass-blur": "Glassmorphism everywhere lowers contrast and muddles hierarchy. Prefer solid surfaces with clear elevation.",
    "radius-sprawl": "Use 2-3 radius tokens with defined uses.",
    "shadow-sprawl": "Use a small elevation scale, only where layering needs to be shown.",
    "off-scale-spacing": "Use the spacing scale (tokens) instead of arbitrary values.",
    "colour-sprawl": "Hard-coded colours outside token definitions; reference colour tokens instead.",
    "oversized-heading": "Very large type pushes useful content away; size headings to their place in the hierarchy.",
    "filler-copy": "Replace with specific text: what it is, what it does, what happens next.",
}

AVOIDED = [
    (re.compile(r"^(lucide|lucide-[\w.-]+|@lucide/[\w.-]+)$"), "Lucide"),
    (re.compile(r"^(@phosphor-icons/[\w.-]+|phosphor-react|phosphor-vue|phosphor-svelte|phosphor-icons)$"), "Phosphor Icons"),
    (re.compile(r"^(@radix-ui/[\w.-]+|radix-ui)$"), "Radix UI"),
    (re.compile(r"^(shadcn|shadcn-ui)$"), "shadcn/ui"),
    (re.compile(r"^(@base-ui-components/[\w.-]+|@base-ui/[\w.-]+|@mui/base)$"), "Base UI"),
]
DERIVATIVES = {
    "radix-vue": "Radix Vue (port of Radix UI)",
    "reka-ui": "Reka UI (successor to Radix Vue)",
    "@radix-ng/primitives": "Radix NG (port of Radix UI)",
    "radix-svelte": "Radix Svelte (port of Radix UI)",
    "shadcn-vue": "shadcn-vue (port of shadcn/ui)",
    "shadcn-svelte": "shadcn-svelte (port of shadcn/ui)",
}

IMPORT_RES = [
    re.compile(r"""(?:import|export)\s[^'";]*?\sfrom\s*['"]([^'"]+)['"]"""),
    re.compile(r"""import\s*['"]([^'"]+)['"]"""),
    re.compile(r"""import\(\s*['"]([^'"]+)['"]\s*\)"""),
    re.compile(r"""require\(\s*['"]([^'"]+)['"]\s*\)"""),
    re.compile(r"""@import\s+(?:url\()?\s*['"]([^'"]+)['"]"""),
]
CDN_RE = re.compile(r"(?:unpkg\.com|cdn\.jsdelivr\.net/npm|esm\.sh|cdn\.skypack\.dev|ga\.jspm\.io/npm:)/?(@[\w.-]+/[\w.-]+|[\w.-]+)")
SHADCN_PATH_RE = re.compile(r"""['"]@/components/ui/[\w./-]+['"]""")

EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF☀-➿⬀-⯿⌚⌛⏩-⏳⏸-⏺ℹ]"
)
COMMENT_START = ("//", "/*", "*", "<!--", "{/*")

GRADIENT_RE = re.compile(r"(?:repeating-)?(?:linear|radial|conic)-gradient\(", re.I)
COLOR_TOKEN_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b|(?:rgba?|hsla?|oklch|oklab)\([^()]*\)|\b[a-zA-Z]+\b")
TW_GRADIENT_RE = re.compile(r"(?<![\w-])(?:bg-gradient-to-|bg-linear-|bg-radial|bg-conic)")
TW_STOP_RE = re.compile(r"(?<![\w-])(?:from|via|to)-(purple|violet|indigo|fuchsia|blue|sky|cyan|pink|rose)-\d{2,3}\b")
TW_FAMILY = {"purple": "purple", "violet": "purple", "indigo": "indigo", "blue": "blue", "sky": "blue",
             "cyan": "blue", "fuchsia": "pink", "pink": "pink", "rose": "pink"}

GRADIENT_TEXT_RE = re.compile(r"(?:-webkit-)?background-clip\s*:\s*text|(?<![\w-])bg-clip-text(?![\w-])")
BLUR_RE = re.compile(r"backdrop-filter\s*:[^;{}]*blur|(?<![\w-])backdrop-blur(?:-[\w\[\].]+)?(?![\w-])")

RADIUS_CSS_RE = re.compile(r"border(?:-(?:top|bottom|start|end)-(?:left|right|start|end))?-radius\s*:\s*([^;{}]+)")
RADIUS_TW_RE = re.compile(r"(?<![\w-])rounded(?:-(?:t|b|l|r|s|e|tl|tr|bl|br|ss|se|es|ee))?(?:-(none|xs|sm|md|lg|xl|2xl|3xl|4xl|full|\[[^\]\s]+\]))?(?![\w-])")
SHADOW_CSS_RE = re.compile(r"box-shadow\s*:\s*([^;{}]+)")
SHADOW_TW_RE = re.compile(r"(?<![\w-])shadow(?:-(2xs|xs|sm|md|lg|xl|2xl|inner|none|\[[^\]\s]+\]))?(?![\w-])")

SPACING_CSS_RE = re.compile(
    r"(?<![\w-])(?:margin|padding)(?:-(?:top|right|bottom|left|inline|block|inline-start|inline-end|block-start|block-end))?\s*:\s*([^;{}]+)"
    r"|(?<![\w-])(?:row-|column-)?gap\s*:\s*([^;{}]+)")
SPACING_TW_RE = re.compile(r"(?<![\w-])-?(?:p|m|px|py|pt|pr|pb|pl|ps|pe|mx|my|mt|mr|mb|ml|ms|me|gap|gap-x|gap-y|space-x|space-y)-\[(-?\d*\.?\d+)(px|rem)\]")
LENGTH_RE = re.compile(r"(-?\d*\.?\d+)(px|rem)\b")

COLOR_LITERAL_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b|(?:rgba?|hsla?|oklch|oklab)\([^()]*\)")
CUSTOM_PROP_LINE_RE = re.compile(r"^\s*--[\w-]+\s*:")

FONT_SIZE_RE = re.compile(r"font-size\s*:\s*([^;{}]+)")
TW_BIG_TEXT_RE = re.compile(r"(?<![\w-])text-(7xl|8xl|9xl)(?![\w-])")

FILLER_PATTERNS = [
    r"lorem ipsum", r"dolor sit amet", r"unlock (?:the|your) (?:full )?(?:power|potential)", r"\bunleash",
    r"\bsupercharge", r"\brevolutioni[sz]e", r"game[- ]chang", r"next[- ]level", r"cutting[- ]edge",
    r"state[- ]of[- ]the[- ]art", r"best[- ]in[- ]class", r"world[- ]class", r"\bseamless(?:ly)?\b",
    r"\beffortless(?:ly)?\b", r"elevate your", r"\bempower(?:s|ing)?\b", r"transform (?:the way|how) you",
    r"harness the power", r"in today'?s fast[- ]paced", r"\ball[- ]in[- ]one\b", r"one[- ]stop[- ]shop",
    r"streamline your", r"boost your productivity", r"like never before", r"say goodbye to",
    r"look no further", r"the future of \w+", r"\breimagin(?:e|ed|ing)\b", r"to the next level",
    r"built for the modern",
]
FILLER_RE = re.compile("|".join(f"(?:{p})" for p in FILLER_PATTERNS), re.I)


def package_name(spec):
    if spec.startswith((".", "/", "~", "http:", "https:", "data:")):
        return None
    parts = spec.split("/")
    name = "/".join(parts[:2]) if spec.startswith("@") else parts[0]
    return name.split("@")[0] if not name.startswith("@") else "@" + name[1:].split("@")[0]


def classify_package(name):
    if not name:
        return None
    for pattern, family in AVOIDED:
        if pattern.match(name):
            return ("avoided", family)
    if name in DERIVATIVES:
        return ("derivative", DERIVATIVES[name])
    return None


def color_family(token):
    if token.isalpha():
        if token.lower() not in NAMED_COLORS or token.lower() == "transparent":
            return None
    try:
        rgba = parse_color(token)
    except ValueError:
        return None
    if rgba[3] < 0.2:
        return None
    h, s, l = rgb_to_hsl(rgba[:3])
    if s < 0.25 or not 0.12 <= l <= 0.92:
        return None
    if 195 <= h < 245:
        return "blue"
    if 245 <= h < 290:
        return "purple"
    if 290 <= h < 345:
        return "pink"
    return None


def balanced_args(text, start):
    """Return text inside the parentheses that open at text[start - 1]."""
    depth, i = 1, start
    while i < len(text) and depth:
        if text[i] == "(":
            depth += 1
        elif text[i] == ")":
            depth -= 1
        i += 1
    return text[start:i - 1]


def to_px(value, unit):
    v = float(value)
    return v * 16 if unit == "rem" else v


class Linter:
    def __init__(self, max_per_rule):
        self.findings = defaultdict(list)
        self.max_per_rule = max_per_rule
        self.files_scanned = 0
        self.radius = Counter()
        self.radius_where = defaultdict(list)
        self.shadow = Counter()
        self.shadow_where = defaultdict(list)
        self.colours = Counter()
        self.colour_where = defaultdict(list)
        self.blur_hits = []
        self.shadcn_path_files = []
        self.saw_components_json = False

    def add(self, rule, where, detail):
        self.findings[rule].append({"rule": rule, "where": where, "detail": detail})

    # ---- whole-file checks -------------------------------------------------
    def check_package_json(self, path, rel):
        try:
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, json.JSONDecodeError):
            return
        for section in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
            for name in (data.get(section) or {}):
                hit = classify_package(name)
                if hit:
                    kind, family = hit
                    label = family if kind == "avoided" else f"{family} — derivative, ask the user"
                    self.add("avoided-library", rel, f'{section} "{name}" ({label})')

    def check_components_json(self, path, rel):
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError:
            return
        if "shadcn" in text:
            self.saw_components_json = True
            self.add("avoided-library", rel, "components.json references shadcn (shadcn/ui project config)")

    # ---- code files --------------------------------------------------------
    def check_code(self, path, rel, ext):
        try:
            if os.path.getsize(path) > MAX_BYTES:
                return
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError:
            return
        self.files_scanned += 1
        newlines = [i for i, ch in enumerate(text) if ch == "\n"]
        lines = text.split("\n")

        def line_no(pos):
            return bisect.bisect_left(newlines, pos) + 1

        def line_text(n):
            return lines[n - 1] if 0 < n <= len(lines) else ""

        def is_comment(n):
            return line_text(n).lstrip().startswith(COMMENT_START)

        loc = lambda pos: f"{rel}:{line_no(pos)}"  # noqa: E731

        # avoided libraries via imports and CDN links
        for rx in IMPORT_RES:
            for m in rx.finditer(text):
                hit = classify_package(package_name(m.group(1)))
                if hit:
                    kind, family = hit
                    label = family if kind == "avoided" else f"{family} — derivative, ask the user"
                    self.add("avoided-library", loc(m.start()), f'imports "{m.group(1)}" ({label})')
        for m in CDN_RE.finditer(text):
            name = m.group(1)
            name = "@" + name[1:].split("@")[0] if name.startswith("@") else name.split("@")[0]
            hit = classify_package(name)
            if hit:
                self.add("avoided-library", loc(m.start()), f'loads "{name}" from a CDN ({hit[1]})')
        if SHADCN_PATH_RE.search(text):
            self.shadcn_path_files.append(rel)

        # emoji used in UI code
        if ext in TEXT_EXT or ext in {".css", ".scss", ".sass", ".less"}:
            seen_lines = set()
            for m in EMOJI_RE.finditer(text):
                n = line_no(m.start())
                if n in seen_lines or is_comment(n) or "console." in line_text(n):
                    continue
                seen_lines.add(n)
                chars = "".join(sorted(set(EMOJI_RE.findall(line_text(n)))))
                self.add("emoji-icon", f"{rel}:{n}", f"{chars}  in: {line_text(n).strip()[:90]}")

        # gradients (CSS)
        for m in GRADIENT_RE.finditer(text):
            args = balanced_args(text, m.end())
            fams = {color_family(t) for t in COLOR_TOKEN_RE.findall(args)} - {None}
            if len(fams) >= 2:
                self.add("purple-blue-gradient", loc(m.start()),
                         f"{'/'.join(sorted(fams))} gradient: {m.group(0)}{args.strip()[:80]})")
        # gradients (Tailwind)
        for n, line in enumerate(lines, 1):
            if TW_GRADIENT_RE.search(line):
                fams = {TW_FAMILY[c] for c in TW_STOP_RE.findall(line)}
                if len(fams) >= 2:
                    stops = " ".join(sorted(set(re.findall(r"(?:from|via|to)-[a-z]+-\d{2,3}", line))))
                    self.add("purple-blue-gradient", f"{rel}:{n}", f"Tailwind gradient {stops}")

        for m in GRADIENT_TEXT_RE.finditer(text):
            self.add("gradient-text", loc(m.start()), line_text(line_no(m.start())).strip()[:90])

        for m in BLUR_RE.finditer(text):
            self.blur_hits.append(loc(m.start()))

        # radii and shadows
        for m in RADIUS_CSS_RE.finditer(text):
            v = " ".join(m.group(1).replace("!important", "").split()).lower()
            if v in {"0", "0px", "none", "50%", "100%", "9999px", "999px", "inherit", "initial"} or "var(" in v:
                continue
            self.radius[v] += 1
            self.radius_where[v].append(loc(m.start()))
        for m in RADIUS_TW_RE.finditer(text):
            v = m.group(1) or "DEFAULT"
            if v in {"none", "full"}:
                continue
            key = f"rounded-{v}" if v != "DEFAULT" else "rounded"
            self.radius[key] += 1
            self.radius_where[key].append(loc(m.start()))
        for m in SHADOW_CSS_RE.finditer(text):
            v = " ".join(m.group(1).replace("!important", "").split()).lower()
            if v in {"none", "0", "inherit", "initial"} or v.startswith("var("):
                continue
            self.shadow[v] += 1
            self.shadow_where[v].append(loc(m.start()))
        if ext in TEXT_EXT:
            for m in SHADOW_TW_RE.finditer(text):
                v = m.group(1) or "DEFAULT"
                if v == "none":
                    continue
                key = f"shadow-{v}" if v != "DEFAULT" else "shadow"
                self.shadow[key] += 1
                self.shadow_where[key].append(loc(m.start()))

        # spacing off the 4px grid
        for m in SPACING_CSS_RE.finditer(text):
            value = m.group(1) or m.group(2) or ""
            if "var(" in value:
                continue
            for num, unit in LENGTH_RE.findall(value):
                px = to_px(num, unit)
                if abs(px) in (0, 1, 2) or abs(px) % 4 == 0:
                    continue
                prop = m.group(0).split(":")[0].strip()
                self.add("off-scale-spacing", loc(m.start()), f"{prop}: {num}{unit} (= {px:g}px)")
        for m in SPACING_TW_RE.finditer(text):
            px = to_px(m.group(1), m.group(2))
            if abs(px) in (0, 1, 2) or abs(px) % 4 == 0:
                continue
            self.add("off-scale-spacing", loc(m.start()), f"{m.group(0)} (= {px:g}px)")

        # colour literals outside token definitions
        if not TOKEN_FILE_HINT.search(os.path.basename(path)):
            for m in COLOR_LITERAL_RE.finditer(text):
                n = line_no(m.start())
                if CUSTOM_PROP_LINE_RE.match(line_text(n)) or is_comment(n):
                    continue
                try:
                    key = to_hex(parse_color(m.group(0))[:3])
                except ValueError:
                    continue
                self.colours[key] += 1
                self.colour_where[key].append(f"{rel}:{n}")

        # oversized type
        for m in FONT_SIZE_RE.finditer(text):
            sizes = [to_px(v, u) for v, u in LENGTH_RE.findall(m.group(1))]
            if sizes and max(sizes) >= 64:
                self.add("oversized-heading", loc(m.start()), f"font-size: {m.group(1).strip()[:60]}")
        if ext in TEXT_EXT:
            for m in TW_BIG_TEXT_RE.finditer(text):
                self.add("oversized-heading", loc(m.start()), m.group(0))

        # filler copy
        if ext in TEXT_EXT:
            per_line = defaultdict(list)
            for m in FILLER_RE.finditer(text):
                n = line_no(m.start())
                line = line_text(n)
                if is_comment(n) or line.lstrip().startswith(("import ", "export ")):
                    continue
                per_line[n].append(m.group(0))
            for n, phrases in sorted(per_line.items()):
                quoted = ", ".join(f'"{p}"' for p in phrases)
                self.add("filler-copy", f"{rel}:{n}", f"{quoted} in: {line_text(n).strip()[:90]}")

    # ---- aggregate checks --------------------------------------------------
    def finish(self):
        if len(self.blur_hits) >= 3:
            for where in self.blur_hits:
                self.add("glass-blur", where, "backdrop blur")
        if len(self.radius) > 4:
            for value, count in self.radius.most_common():
                self.add("radius-sprawl", self.radius_where[value][0], f"{value}  (used {count}x)")
        if len(self.shadow) > 4:
            for value, count in self.shadow.most_common():
                self.add("shadow-sprawl", self.shadow_where[value][0], f"{value[:70]}  (used {count}x)")
        if len(self.colours) > 16:
            for value, count in self.colours.most_common():
                self.add("colour-sprawl", self.colour_where[value][0], f"{value}  (used {count}x)")
        if self.shadcn_path_files and not self.saw_components_json:
            sample = ", ".join(self.shadcn_path_files[:3])
            self.add("avoided-library", sample,
                     f"{len(self.shadcn_path_files)} file(s) import from '@/components/ui/', the shadcn/ui convention — confirm whether shadcn/ui is in use")


def iter_files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p, os.path.dirname(os.path.abspath(p))
            continue
        base = os.path.abspath(p)
        for root, dirs, files in os.walk(p):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            for f in sorted(files):
                yield os.path.join(root, f), base


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="+", help="files or folders to scan")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--max-per-rule", type=int, default=25, help="items listed per rule (default 25)")
    parser.add_argument("--strict", action="store_true", help="exit 1 if anything is found")
    args = parser.parse_args(argv)

    lint = Linter(args.max_per_rule)
    for path, base in iter_files(args.paths):
        rel = os.path.relpath(os.path.abspath(path), base)
        name = os.path.basename(path)
        ext = os.path.splitext(name)[1].lower()
        if name == "package.json":
            lint.check_package_json(path, rel)
        elif name == "components.json":
            lint.check_components_json(path, rel)
        elif ext in CODE_EXT and not name.endswith((".min.js", ".min.css", ".map")):
            lint.check_code(path, rel, ext)
    lint.finish()

    order = list(RULE_NOTES)
    total = sum(len(v) for v in lint.findings.values())
    if args.json:
        print(json.dumps({
            "files_scanned": lint.files_scanned,
            "summary": {r: len(lint.findings[r]) for r in order if lint.findings.get(r)},
            "findings": [f for r in order for f in lint.findings.get(r, [])],
        }, indent=2, ensure_ascii=False))
    else:
        print("# design_lint report")
        print(f"Scanned {lint.files_scanned} code file(s) in: {', '.join(args.paths)}")
        print("Findings are prompts for review, not verdicts: fix them, or note why the pattern is right for this product.")
        if not total:
            print("\nNo findings.")
        for rule in order:
            items = lint.findings.get(rule)
            if not items:
                continue
            print(f"\n## {rule} — {len(items)}")
            print(RULE_NOTES[rule])
            for item in items[: args.max_per_rule]:
                print(f"- {item['where']} — {item['detail']}")
            if len(items) > args.max_per_rule:
                print(f"- … and {len(items) - args.max_per_rule} more")
        if total:
            print("\n## Summary")
            print(" · ".join(f"{r} {len(lint.findings[r])}" for r in order if lint.findings.get(r)))
    return 1 if (args.strict and total) else 0


if __name__ == "__main__":
    sys.exit(main())
