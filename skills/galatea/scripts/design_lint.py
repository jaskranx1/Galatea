#!/usr/bin/env python3
"""Heuristic scan of a UI codebase or prototype for "AI-generated design" tells.

Usage
  python3 design_lint.py PATH [PATH ...] [--json] [--max-per-rule N] [--strict]

Every finding is a prompt for review, not a verdict. Some patterns are right
for a particular product: keep those and write down why. Fix the rest.

Each rule has a tier (references/08-anti-ai-design.md):
  floor   access and honesty: never waived on your own judgement
  reflex  a generator default: fix it, or waive it with a reason specific to the screen
  polish  finishing detail: fix it, or say why not

Rules
  floor   focus-outline-removed  outline removed with no :focus-visible replacement (F2)
  floor   reduced-motion-missing animation or transform motion with no prefers-reduced-motion handling (F4)
  floor   zoom-disabled          user-scalable=no or maximum-scale=1 in the viewport (F5)
  reflex  avoided-library        Lucide, Phosphor Icons, shadcn/ui, Radix UI, Base UI in package.json,
                                 components.json, imports or CDN links; ports reported separately (R39)
  reflex  emoji-icon             emoji and pictographic symbols in UI code (R24)
  reflex  purple-blue-gradient   gradients mixing purple/violet with blue/indigo or pink (R1)
  reflex  gradient-text          background-clip: text, bg-clip-text (R2)
  reflex  glass-blur             backdrop blur used 3+ times (R3)
  reflex  glow-shadow            zero-offset coloured glow shadows; Tailwind coloured shadows (R4)
  reflex  default-palette        Tailwind's indigo, violet and purple used as the palette (R5)
  reflex  oversized-heading      text >= 64px / 4rem, Tailwind text-7xl and up (R16)
  reflex  tracked-caps           uppercase text with letter-spacing (eyebrows, labels) (R17-R18)
  reflex  template-punctuation   "A · B · C" meta, "Learn more →", "WORD — fragment" labels (R21)
  reflex  default-typeface       only default faces (Inter, Roboto, system-ui...) or none declared (R23)
  reflex  filler-copy            buzzwords, filler phrases and placeholder names (R28-R29)
  reflex  hover-scale            hover lift or scale on elements (R32)
  reflex  transition-all         transition: all / transition-all (R34)
  reflex  layout-animation       transitions or keyframes on width, height, top, left, margin, padding (R34)
  reflex  decorative-motion      ping, bounce and infinite pulse animations (R35)
  reflex  radius-sprawl          more than 4 distinct corner-radius values (R37)
  reflex  shadow-sprawl          more than 4 distinct shadow values (R37)
  reflex  off-scale-spacing      margin/padding/gap values off a 4px grid (R37)
  reflex  colour-sprawl          more than 16 distinct hard-coded colours outside tokens (R37)
  reflex  side-stripe            thick left/start borders used as an accent (R38)
  reflex  viewport-height        heights in vh or Tailwind h-screen; use dvh or svh (VDI 7)
  polish  scale-from-zero        animations starting from scale(0); start from 0.95 (VDI 10.3)
  polish  pure-black             #000 text or backgrounds; use the neutral ramp's dark end (VDI 5.4)

Exit code: 0 (advisory). With --strict, 1 when any floor or reflex finding exists.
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

RULES = {
    # name: (tier, reference, note)
    "focus-outline-removed": ("floor", "F2", "Outline removed with no :focus-visible style anywhere. Keyboard users lose their place: give every control a visible focus ring (2px, 3:1)."),
    "reduced-motion-missing": ("floor", "F4", "Motion with no prefers-reduced-motion handling anywhere in the project. Add a reduced path: an opacity change or nothing."),
    "zoom-disabled": ("floor", "F5", "Pinch zoom disabled. Remove user-scalable=no and maximum-scale=1."),
    "avoided-library": ("reflex", "R39", "Default-avoid list: Lucide, Phosphor Icons, shadcn/ui, Radix UI, Base UI. Use one only with the user's explicit approval; ask about ports and derivatives."),
    "emoji-icon": ("reflex", "R24", "Use one coherent icon family or purposeful custom SVGs (with accessible names) instead of emoji. Emoji as content is fine."),
    "purple-blue-gradient": ("reflex", "R1", "The default 'AI' gradient. Derive colour from brand and research; keep gradients only where they carry meaning."),
    "gradient-text": ("reflex", "R2", "Gradient-filled headings are a common generated-UI tell and often fail contrast."),
    "glass-blur": ("reflex", "R3", "Glassmorphism everywhere lowers contrast and muddles hierarchy. Prefer solid surfaces with clear elevation."),
    "glow-shadow": ("reflex", "R4", "Coloured glow with no offset: atmosphere without information. Use shadows with offset and blur, tinted with the neutral hue."),
    "default-palette": ("reflex", "R5", "A framework's default palette reads as a default. Mix a palette for the product in OKLCH (scripts/palette.py)."),
    "oversized-heading": ("reflex", "R16", "Very large type pushes useful content away; size headings to their place in the hierarchy."),
    "tracked-caps": ("reflex", "R17-R18", "Tracked all-caps labels and eyebrows are template chrome. Use sentence case in the body face, a step smaller."),
    "template-punctuation": ("reflex", "R21", "Middle-dot meta, arrows glued to links and 'WORD — fragment' labels are template chrome. Use line breaks, columns and plain words."),
    "default-typeface": ("reflex", "R23", "Only default typefaces in use. Confirm it's a choice and record the reason, or choose a face for the direction (VDI 6.1)."),
    "filler-copy": ("reflex", "R28-R29", "Replace with specific text: what it is, what it does, what happens next. Placeholder names hide real layout problems."),
    "hover-scale": ("reflex", "R32", "Hover lift or scale on every card is noise. One hover signal per interactive element, on its container."),
    "transition-all": ("reflex", "R34", "transition: all animates properties you didn't intend. List the properties; animate transform and opacity."),
    "layout-animation": ("reflex", "R34", "Animating layout properties is janky. Animate transform and opacity instead."),
    "decorative-motion": ("reflex", "R35", "Pulsing, pinging or bouncing elements pull attention without a cause. Use motion only for a status that needs attention."),
    "radius-sprawl": ("reflex", "R37", "Use 2-3 radius tokens with defined uses."),
    "shadow-sprawl": ("reflex", "R37", "Use a small elevation scale, only where layering needs to be shown."),
    "off-scale-spacing": ("reflex", "R37", "Use the spacing scale (tokens) instead of arbitrary values."),
    "colour-sprawl": ("reflex", "R37", "Hard-coded colours outside token definitions; reference colour tokens instead."),
    "side-stripe": ("reflex", "R38", "A thick side stripe on cards and callouts is a template accent. Use a hairline, a tint, or nothing."),
    "viewport-height": ("reflex", "VDI 7", "vh ignores mobile browser bars, so content hides under them. Use dvh or svh (Tailwind h-dvh, min-h-svh)."),
    "scale-from-zero": ("polish", "VDI 10.3", "Nothing in the real world appears from nothing. Start from scale(0.95) with opacity 0."),
    "pure-black": ("polish", "VDI 5.4", "Pure black is harsh on screens. Use the neutral ramp's dark end for text and dark surfaces (scrims with opacity are fine)."),
}
TIER_ORDER = {"floor": 0, "reflex": 1, "polish": 2}
RULE_NOTES = {name: note for name, (_, _, note) in RULES.items()}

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
FILLER_PATTERNS += [
    r"\bnext[- ]gen(?:eration)?\b", r"\bfuture[- ]proof", r"\bindustry[- ]leading\b", r"\bmission[- ]critical\b",
    r"\bsynerg(?:y|ies|ise|ize)\b", r"\belevat(?:e|es|ing) (?:your|the)\b", r"\bunlock (?:new|more|your)\b",
    r"\bjohn doe\b", r"\bjane doe\b", r"\bjohn smith\b", r"\bacme(?: (?:inc|corp|co))?\b",
    r"\byour company\b", r"\bcompany name\b", r"\bquietly trusted by\b", r"\btrusted by (?:thousands|millions)\b",
]
FILLER_RE = re.compile("|".join(f"(?:{p})" for p in FILLER_PATTERNS), re.I)

CSS_EXT = {".css", ".scss", ".sass", ".less"}
LAYOUT_PROPS = {"width", "height", "min-width", "max-width", "min-height", "max-height", "top", "left", "right",
                "bottom", "inset", "margin", "padding"}
TRANSITION_ALL_RE = re.compile(r"transition(?:-property)?\s*:\s*all\b|(?<![\w-])transition-all(?![\w-])", re.I)
TRANSITION_DECL_RE = re.compile(r"(?<![\w-])transition(?:-property)?\s*:\s*([^;{}]+)", re.I)
KEYFRAMES_RE = re.compile(r"@(?:-webkit-)?keyframes\s+[\w-]+\s*\{")
KEYFRAME_PROP_RE = re.compile(r"(?<![\w-])(width|height|min-width|max-width|min-height|max-height|top|left|right|bottom|margin(?:-[a-z]+)?|padding(?:-[a-z]+)?)\s*:")
SCALE_ZERO_RE = re.compile(r"scale(?:3d)?\(\s*0(?:\.0+)?\s*[,)]|(?<![\w-])scale\s*:\s*0(?![.\d])|(?<![\w:-])scale-0(?![\w.-])")
SHADOW_DECL_RE = re.compile(r"(?<![\w-])(?:box|text)-shadow\s*:\s*([^;{}]+)", re.I)
TW_COLOUR_NAMES = "red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose"
TW_COLOURED_SHADOW_RE = re.compile(r"(?<![\w-])shadow-(?:%s)-\d{2,3}(?:/\d+)?(?![\w-])|(?<![\w-])shadow-\[0_0_\d+px_[^\]]+\]" % TW_COLOUR_NAMES)
SIDE_STRIPE_CSS_RE = re.compile(r"border-(?:left|inline-start)(?:-width)?\s*:\s*(\d+(?:\.\d+)?)px", re.I)
SIDE_STRIPE_TW_RE = re.compile(r"(?<![\w-])border-[ls]-(?:4|8|\[(?:[3-9]|\d{2,})px\])(?![\w-])")
TW_UPPER_RE = re.compile(r"(?<![\w:-])uppercase(?![\w-])")
TW_TRACKING_RE = re.compile(r"(?<![\w-])tracking-(?:wide|wider|widest|\[[\d.]+(?:em|px|rem)\])(?![\w-])")
CSS_BLOCK_RE = re.compile(r"([^{}]*)\{([^{}]*)\}")
LETTER_SPACING_RE = re.compile(r"letter-spacing\s*:\s*(-?\d*\.?\d+)(em|px|rem)", re.I)
VH_HEIGHT_RE = re.compile(r"(?<![\w-])(?:min-|max-)?height\s*:\s*[^;{}]*?(?<![\w.])(\d+(?:\.\d+)?)vh\b", re.I)
TW_SCREEN_RE = re.compile(r"(?<![\w-])(?:min-h|max-h|h)-(?:screen|\[\d+vh\])(?![\w-])")
MOTION_RE = re.compile(
    r"@(?:-webkit-)?keyframes\s|(?<![\w-])animation(?:-name)?\s*:\s*(?!none\b)[\w-]"
    r"|(?<![\w-])transition(?:-property)?\s*:[^;{}]*\b(?:transform|all|translate|scale|rotate)\b"
    r"|(?<![\w-])animate-(?!none\b)[\w\[]|(?<![\w-])transition-(?:transform|all)(?![\w-])"
    r"|(?:hover|group-hover|focus):-?(?:translate|scale|rotate)-"
    r"|from\s+['\"](?:framer-motion|motion/react|motion)['\"]|(?<![\w.])gsap\.", re.I)
REDUCED_MOTION_RE = re.compile(r"prefers-reduced-motion|motion-reduce:|motion-safe:|useReducedMotion|reducedMotion", re.I)
FOCUS_VISIBLE_RE = re.compile(r":focus-visible|focus-visible:|:-moz-focusring", re.I)
OUTLINE_NONE_RE = re.compile(r"(?<![\w-])outline\s*:\s*(?:none|0(?:px)?)\s*(?:!important)?\s*(?:;|$)", re.I)
TW_OUTLINE_NONE_RE = re.compile(r"(?<![\w-])(?:focus:)?outline-(?:none|hidden|0)(?![\w-])")
TW_FOCUS_REPLACEMENT_RE = re.compile(r"(?:focus|focus-visible|focus-within):(?:ring|border|shadow|outline-(?!none|hidden|0)|bg-|underline)")
VIEWPORT_META_RE = re.compile(r"<meta[^>]+name\s*=\s*['\"]viewport['\"][^>]*>", re.I)
ZOOM_OFF_RE = re.compile(r"user-scalable\s*=\s*(?:no|0)\b|maximum-scale\s*=\s*1(?:\.0+)?(?![\d.])", re.I)
ZOOM_OFF_JS_RE = re.compile(r"userScalable\s*:\s*false|maximumScale\s*:\s*1(?![\d.])")
TW_DEFAULT_PALETTE_RE = re.compile(r"(?<![\w-])(?:bg|text|border|ring|from|via|to|fill|stroke|outline|accent|decoration|divide|caret|placeholder)-(indigo|violet|purple)-(?:50|[1-9]00|950)(?![\w-])")
TW_DEFAULT_HEX = {"#818cf8", "#6366f1", "#4f46e5", "#4338ca", "#a78bfa", "#8b5cf6", "#7c3aed", "#6d28d9",
                  "#c084fc", "#a855f7", "#9333ea", "#7e22ce"}
TW_DECORATIVE_RE = re.compile(r"(?<![\w-])animate-(ping|bounce|pulse)(?![\w-])")
CSS_DECORATIVE_RE = re.compile(r"(?<![\w-])animation\s*:[^;{}]*\b(pulse|ping|bounce|glow|float|wiggle|breathe)\w*\b[^;{}]*\binfinite\b"
                               r"|(?<![\w-])animation\s*:[^;{}]*\binfinite\b[^;{}]*\b(pulse|ping|bounce|glow|float|wiggle|breathe)\w*", re.I)
LOADING_CONTEXT_RE = re.compile(r"skeleton|loading|loader|placeholder|shimmer|aria-busy|spinner", re.I)
TW_HOVER_SCALE_RE = re.compile(r"(?<![\w-])(?:hover|group-hover):(?:scale-(?:\d+|\[[^\]]+\])|-translate-y-[\w\[\].]+)")
MIDDOT_META_RE = re.compile(r"\S\s*(?:·|&middot;|&#183;)\s*\S[^\n]*?\S\s*(?:·|&middot;|&#183;)\s*\S")
ARROW_SUFFIX_RE = re.compile(r"[A-Za-z][^<>{}\n]{0,40}?\s(?:→|&rarr;|&#8594;|&#x2192;)\s*(?=<|['\"`]|\{|$)")
WORD_FRAGMENT_RE = re.compile(r"(?:>|['\"`])\s*[A-Z]{3,}\s+[—–]\s+[A-Za-z]")
FONT_FAMILY_RE = re.compile(r"font-family\s*:\s*([^;{}]+)", re.I)
FONT_JS_RE = re.compile(r"fontFamily\s*:\s*(\{[^{}]*\}|\[[^\]]*\]|['\"][^'\"]+['\"])")
GOOGLE_FONTS_RE = re.compile(r"fonts\.googleapis\.com/css2?\?([^\"'\s>]+)")
NEXT_FONT_RE = re.compile(r"import\s*\{([^}]*)\}\s*from\s*['\"]next/font/google['\"]")
GENERIC_FACES = {"serif", "sans-serif", "monospace", "cursive", "fantasy", "inherit", "initial", "unset",
                 "ui-serif", "ui-sans-serif", "ui-monospace", "ui-rounded", "math", "emoji", "fangsong",
                 "apple color emoji", "segoe ui emoji", "segoe ui symbol", "noto color emoji"}
MONO_FACES = {"sfmono-regular", "sf mono", "menlo", "monaco", "consolas", "liberation mono", "courier new",
              "courier", "jetbrains mono", "fira code", "roboto mono", "source code pro", "ibm plex mono", "geist mono"}
DEFAULT_FACES = {"inter", "roboto", "arial", "helvetica", "helvetica neue", "system-ui", "-apple-system",
                 "blinkmacsystemfont", "segoe ui", "open sans", "poppins", "lato", "montserrat", "noto sans",
                 "ubuntu", "cantarell", "oxygen", "fira sans", "droid sans"}
PURE_BLACK_CSS_RE = re.compile(r"(?<![\w-])(?:color|background(?:-color)?)\s*:\s*(?:#000(?:000)?\b|black\b|rgb\(\s*0\s*,\s*0\s*,\s*0\s*\))", re.I)
PURE_BLACK_TW_RE = re.compile(r"(?<![\w:/-])(?:bg|text)-black(?![\w/-])")


def split_top_level(value, sep=","):
    """Split on `sep` outside parentheses."""
    parts, depth, cur = [], 0, []
    for ch in value:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == sep and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur))
    return [p.strip() for p in parts if p.strip()]


def is_glow(shadow):
    """A shadow with zero offsets, a real blur and a chromatic colour."""
    if "inset" in shadow.lower():
        return False
    tokens = split_top_level(shadow, " ")
    nums, colour = [], None
    for t in tokens:
        m = re.fullmatch(r"(-?\d*\.?\d+)(px|rem|em)?", t)
        if m:
            nums.append(to_px(m.group(1), m.group(2) or "px") if (m.group(2) or "px") != "em" else float(m.group(1)) * 16)
            continue
        try:
            colour = parse_color(t)
        except ValueError:
            continue
    if len(nums) < 3 or colour is None or nums[0] != 0 or nums[1] != 0 or nums[2] < 6:
        return False
    if colour[3] < 0.15:
        return False
    h, sat, light = rgb_to_hsl(colour[:3])
    return sat >= 0.3 and 0.15 <= light <= 0.9


def keyframe_blocks(text):
    for m in KEYFRAMES_RE.finditer(text):
        depth, i = 0, m.end() - 1
        while i < len(text):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        yield m.start(), text[m.end():i]


def font_names(value):
    names = []
    for part in re.split(r"[,\[\]{}]", value):
        name = part.strip().strip("'\"` ").strip()
        if not name or name.startswith(("var(", "theme(", "$", "--")) or ":" in name:
            continue
        names.append(name.lower())
    return names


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
        self.motion_hits = []
        self.reduced_motion_seen = False
        self.focus_visible_seen = False
        self.outline_candidates = []
        self.font_faces = set()
        self.font_declared = False

    def add(self, rule, where, detail):
        tier, ref, _ = RULES[rule]
        self.findings[rule].append({"rule": rule, "tier": tier, "ref": ref, "where": where, "detail": detail})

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

        self.check_motion(text, rel, ext, lines, line_no, line_text, is_comment, loc)
        self.check_chrome(text, rel, ext, lines, line_no, line_text, is_comment, loc)

    def check_motion(self, text, rel, ext, lines, line_no, line_text, is_comment, loc):
        if REDUCED_MOTION_RE.search(text):
            self.reduced_motion_seen = True
        for m in MOTION_RE.finditer(text):
            if len(self.motion_hits) < 5 and not is_comment(line_no(m.start())):
                self.motion_hits.append(loc(m.start()))
        for m in TRANSITION_ALL_RE.finditer(text):
            if not is_comment(line_no(m.start())):
                self.add("transition-all", loc(m.start()), line_text(line_no(m.start())).strip()[:90])
        for m in TRANSITION_DECL_RE.finditer(text):
            props = {part.split()[0].lower() for part in split_top_level(m.group(1)) if part.split()}
            hit = sorted(p for p in props if p in LAYOUT_PROPS or p.startswith(("margin-", "padding-")))
            if hit and not is_comment(line_no(m.start())):
                self.add("layout-animation", loc(m.start()), f"transition on {', '.join(hit)}")
        for start, body in keyframe_blocks(text):
            props = sorted({p.lower() for p in KEYFRAME_PROP_RE.findall(body)})
            if props:
                self.add("layout-animation", loc(start), f"@keyframes animates {', '.join(props)}")
        for m in SCALE_ZERO_RE.finditer(text):
            n = line_no(m.start())
            if not is_comment(n):
                self.add("scale-from-zero", f"{rel}:{n}", line_text(n).strip()[:90])
        for n, line in enumerate(lines, 1):
            if is_comment(n):
                continue
            for m in TW_DECORATIVE_RE.finditer(line):
                if m.group(1) == "pulse" and LOADING_CONTEXT_RE.search(line):
                    continue
                self.add("decorative-motion", f"{rel}:{n}", m.group(0))
            if ext in TEXT_EXT:
                for m in TW_HOVER_SCALE_RE.finditer(line):
                    self.add("hover-scale", f"{rel}:{n}", m.group(0))
        for m in CSS_DECORATIVE_RE.finditer(text):
            n = line_no(m.start())
            if not LOADING_CONTEXT_RE.search(line_text(n)):
                self.add("decorative-motion", f"{rel}:{n}", line_text(n).strip()[:90])
        for block in CSS_BLOCK_RE.finditer(text):
            selector, body = block.group(1), block.group(2)
            if ":hover" in selector and re.search(r"transform\s*:[^;]*(?:scale\(|translateY\(\s*-)", body):
                self.add("hover-scale", loc(block.start(2)), f"{selector.strip()[-60:]} {{ transform … }}")

    def check_chrome(self, text, rel, ext, lines, line_no, line_text, is_comment, loc):
        if FOCUS_VISIBLE_RE.search(text):
            self.focus_visible_seen = True
        # outline removed (CSS blocks); judged against the whole project in finish()
        for block in CSS_BLOCK_RE.finditer(text):
            selector, body = block.group(1), block.group(2)
            if OUTLINE_NONE_RE.search(body) and ":not(:focus-visible)" not in selector \
                    and not re.search(r"box-shadow|border(?:-color)?\s*:", body):
                self.outline_candidates.append((loc(block.start(2)), selector.strip()[-60:]))
        for n, line in enumerate(lines, 1):
            if is_comment(n):
                continue
            if ext in TEXT_EXT and TW_OUTLINE_NONE_RE.search(line) and not TW_FOCUS_REPLACEMENT_RE.search(line):
                self.outline_candidates.append((f"{rel}:{n}", TW_OUTLINE_NONE_RE.search(line).group(0)))
            if TW_UPPER_RE.search(line) and TW_TRACKING_RE.search(line):
                self.add("tracked-caps", f"{rel}:{n}", f"uppercase {TW_TRACKING_RE.search(line).group(0)}")
            for m in TW_DEFAULT_PALETTE_RE.finditer(line):
                self.add("default-palette", f"{rel}:{n}", m.group(0))
            if ext in TEXT_EXT:
                for m in TW_COLOURED_SHADOW_RE.finditer(line):
                    self.add("glow-shadow", f"{rel}:{n}", m.group(0))
                for m in SIDE_STRIPE_TW_RE.finditer(line):
                    self.add("side-stripe", f"{rel}:{n}", m.group(0))
                for m in TW_SCREEN_RE.finditer(line):
                    self.add("viewport-height", f"{rel}:{n}", m.group(0))
                for m in PURE_BLACK_TW_RE.finditer(line):
                    self.add("pure-black", f"{rel}:{n}", m.group(0))
                stripped = line.strip()
                if not stripped.startswith(("import ", "export ", "//", "*")):
                    if MIDDOT_META_RE.search(line):
                        self.add("template-punctuation", f"{rel}:{n}", f"middle-dot meta: {stripped[:80]}")
                    if ARROW_SUFFIX_RE.search(line):
                        self.add("template-punctuation", f"{rel}:{n}", f"arrow suffix: {stripped[:80]}")
                    if WORD_FRAGMENT_RE.search(line):
                        self.add("template-punctuation", f"{rel}:{n}", f"WORD — fragment label: {stripped[:80]}")
        # tracked caps in CSS rule blocks
        for block in CSS_BLOCK_RE.finditer(text):
            body = block.group(2)
            if re.search(r"text-transform\s*:\s*uppercase", body, re.I):
                ls = LETTER_SPACING_RE.search(body)
                if ls:
                    value, unit = float(ls.group(1)), ls.group(2).lower()
                    if (unit == "em" and value > 0.03) or (unit in ("px", "rem") and to_px(value, unit) >= 0.5):
                        self.add("tracked-caps", loc(block.start(2)),
                                 f"{block.group(1).strip()[-50:]} {{ uppercase; letter-spacing: {ls.group(1)}{unit} }}")
        # glow shadows
        for m in SHADOW_DECL_RE.finditer(text):
            for part in split_top_level(m.group(1)):
                if is_glow(part):
                    self.add("glow-shadow", loc(m.start()), part[:80])
                    break
        # side stripes, vh heights, pure black, default palette hexes
        for m in SIDE_STRIPE_CSS_RE.finditer(text):
            if float(m.group(1)) >= 3 and "transparent" not in line_text(line_no(m.start())):
                self.add("side-stripe", loc(m.start()), m.group(0))
        for m in VH_HEIGHT_RE.finditer(text):
            if float(m.group(1)) >= 50:
                self.add("viewport-height", loc(m.start()), m.group(0).strip()[:70])
        for m in PURE_BLACK_CSS_RE.finditer(text):
            n = line_no(m.start())
            if not is_comment(n) and not CUSTOM_PROP_LINE_RE.match(line_text(n)):
                self.add("pure-black", f"{rel}:{n}", m.group(0))
        for m in COLOR_LITERAL_RE.finditer(text):
            if m.group(0).lower() in TW_DEFAULT_HEX:
                self.add("default-palette", loc(m.start()), f"{m.group(0)} (a Tailwind default)")
        # viewport zoom
        for m in VIEWPORT_META_RE.finditer(text):
            if ZOOM_OFF_RE.search(m.group(0)):
                self.add("zoom-disabled", loc(m.start()), m.group(0)[:100])
        for m in ZOOM_OFF_JS_RE.finditer(text):
            self.add("zoom-disabled", loc(m.start()), m.group(0))
        # typefaces, judged in finish()
        for m in FONT_FAMILY_RE.finditer(text):
            self.font_declared = True
            self.font_faces.update(font_names(m.group(1)))
        for m in FONT_JS_RE.finditer(text):
            self.font_declared = True
            self.font_faces.update(font_names(m.group(1)))
        for m in GOOGLE_FONTS_RE.finditer(text):
            self.font_declared = True
            for fam in re.findall(r"family=([^&:;]+)", m.group(1)):
                self.font_faces.add(fam.replace("+", " ").lower())
        for m in NEXT_FONT_RE.finditer(text):
            self.font_declared = True
            for name in m.group(1).split(","):
                name = name.split(" as ")[0].strip()
                if name:
                    self.font_faces.add(name.replace("_", " ").lower())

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
        if self.motion_hits and not self.reduced_motion_seen:
            self.add("reduced-motion-missing", self.motion_hits[0],
                     f"motion at {', '.join(self.motion_hits[:5])} and no prefers-reduced-motion anywhere")
        if self.outline_candidates and not self.focus_visible_seen:
            for where, what in self.outline_candidates:
                self.add("focus-outline-removed", where, what)
        if self.files_scanned:
            chosen = {f for f in self.font_faces if f not in GENERIC_FACES and f not in MONO_FACES}
            if not self.font_declared:
                self.add("default-typeface", "(project)", "no typeface declared: the framework or browser default is in use")
            elif chosen and chosen <= DEFAULT_FACES:
                self.add("default-typeface", "(project)", "only default faces: " + ", ".join(sorted(chosen)))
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
    parser.add_argument("--strict", action="store_true", help="exit 1 if any floor or reflex finding exists")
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

    order = sorted(RULES, key=lambda r: TIER_ORDER[RULES[r][0]])
    total = sum(len(v) for v in lint.findings.values())
    by_tier = Counter()
    for rule, items in lint.findings.items():
        by_tier[RULES[rule][0]] += len(items)
    if args.json:
        print(json.dumps({
            "files_scanned": lint.files_scanned,
            "by_tier": {t: by_tier[t] for t in TIER_ORDER if by_tier[t]},
            "summary": {r: len(lint.findings[r]) for r in order if lint.findings.get(r)},
            "findings": [f for r in order for f in lint.findings.get(r, [])],
        }, indent=2, ensure_ascii=False))
    else:
        print("# design_lint report")
        print(f"Scanned {lint.files_scanned} code file(s) in: {', '.join(args.paths)}")
        print("Findings are prompts for review, not verdicts. Floor: fix. Reflex: fix, or waive with a reason "
              "specific to the screen. Polish: fix, or say why not.")
        if not total:
            print("\nNo findings.")
        current_tier = None
        for rule in order:
            items = lint.findings.get(rule)
            if not items:
                continue
            tier, ref, note = RULES[rule]
            if tier != current_tier:
                current_tier = tier
                print(f"\n# {tier.capitalize()}")
            print(f"\n## {rule} [{tier} {ref}] — {len(items)}")
            print(note)
            for item in items[: args.max_per_rule]:
                print(f"- {item['where']} — {item['detail']}")
            if len(items) > args.max_per_rule:
                print(f"- … and {len(items) - args.max_per_rule} more")
        if total:
            print("\n## Summary")
            print(" · ".join(f"{t} {by_tier[t]}" for t in TIER_ORDER if by_tier[t]))
            print(" · ".join(f"{r} {len(lint.findings[r])}" for r in order if lint.findings.get(r)))
    blocking = by_tier["floor"] + by_tier["reflex"]
    return 1 if (args.strict and blocking) else 0


if __name__ == "__main__":
    sys.exit(main())
