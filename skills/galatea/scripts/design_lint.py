#!/usr/bin/env python3
"""Heuristic scan of a UI codebase or prototype for "AI-generated design" tells.

Usage
  python3 design_lint.py PATH [PATH ...] [--json] [--max-per-rule N] [--strict]

Every finding is a prompt for review, not a verdict. Some patterns are right
for a particular product: keep those and write down why. Fix the rest.

Each rule has a tier (references/08-anti-ai-design.md):
  floor   access and honesty: never waived on your own judgement
  reflex  a hard tell (R1-R12): fix it, or waive it with a reason specific to the screen
  review  an idiom allowed when executed well: compare it with its row in current-craft.md §4
  polish  finishing detail and token discipline: fix it, or say why not

Rules
  floor   focus-outline-removed  outline removed with no :focus-visible replacement (F2)
  floor   reduced-motion-missing animation or transform motion with no prefers-reduced-motion handling (F4)
  floor   zoom-disabled          user-scalable=no or maximum-scale=1 in the viewport (F5)
  reflex  purple-blue-gradient   gradients mixing purple/violet with blue/indigo or pink (R1)
  reflex  gradient-text          background-clip: text, bg-clip-text (R2)
  reflex  emoji-icon             emoji and pictographic symbols in UI code (R8)
  reflex  buzzword-copy          buzzwords and filler phrases (R9)
  reflex  placeholder-content    lorem ipsum and placeholder names such as Jane Doe or Acme (R10)
  reflex  transition-all         transition: all / transition-all (R11)
  reflex  layout-animation       transitions or keyframes on width, height, top, left, margin, padding (R11)
  review  library-default-look   shadcn/ui, Radix Themes, Lucide or Phosphor in use (07-resource-discovery §7)
  review  glass-blur             backdrop blur with no solid fallback, or used 3+ times (Glass and blur)
  review  glow-shadow            zero-offset coloured glow shadows; Tailwind coloured shadows (Gradient and glow)
  review  default-palette        Tailwind's indigo, violet and purple used as the palette (Colour)
  review  side-stripe            thick left/start borders used as an accent (Colour)
  review  oversized-heading      text >= 64px / 4rem, Tailwind text-7xl and up (Type)
  review  default-typeface       only default faces (Inter, Roboto, system-ui...) or none declared (Type)
  review  tracked-caps           uppercase text with letter-spacing (Eyebrows and all-caps labels)
  review  template-punctuation   "A · B · C" meta, "Learn more →", "WORD — fragment" (Eyebrows and all-caps labels)
  review  hover-scale            hover lift or scale on elements (Motion)
  review  decorative-motion      ping, bounce and infinite pulse animations (Motion)
  review  type-size-budget       more than two distinct font sizes above 24px in one file (VDI 6.2)
  review  shared-exploration-base direction-*.html files sharing a local stylesheet, script or :root block (06 §6.3)
  review  image-as-icon          a .jpg, .jpeg, .webp, .avif or .png <img> shown at 48px or less (VDI 9.2)
  polish  radius-sprawl          more than 4 distinct corner-radius values (VDI 13, token lock)
  polish  shadow-sprawl          more than 4 distinct shadow values (VDI 13)
  polish  off-scale-spacing      margin/padding/gap values off a 4px grid (VDI 13)
  polish  colour-sprawl          more than 16 distinct hard-coded colours outside tokens (VDI 13)
  polish  viewport-height        heights in vh or Tailwind h-screen; use dvh or svh (VDI 7)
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
    "purple-blue-gradient": ("reflex", "R1", "The default 'AI' gradient. Take colour from the brand and the World line; a gradient only where it carries meaning, such as a data scale."),
    "gradient-text": ("reflex", "R2", "Gradient text stands in for typography and often fails contrast. Use a solid colour; emphasise with weight, size or the display face."),
    "emoji-icon": ("reflex", "R8", "Use one coherent icon family or purposeful custom SVGs (with accessible names) instead of emoji. Emoji as content is fine."),
    "buzzword-copy": ("reflex", "R9", "Buzzwords say nothing. Write what it is, what it does and what happens next, in this product's words."),
    "placeholder-content": ("reflex", "R10", "Placeholders hide real layout problems. Use plausible domain content with worst cases, labelled as illustrative."),
    "transition-all": ("reflex", "R11", "transition: all animates properties you didn't intend. List the properties; animate transform and opacity."),
    "layout-animation": ("reflex", "R11", "Animating layout properties is janky. Animate transform and opacity instead."),
    "library-default-look": ("review", "07-resource-discovery §7", "The library is allowed; its default look is not. Restyle every component to the approved tokens. Lucide and Phosphor: record why they fit the direction."),
    "glass-blur": ("review", 'current-craft §4 "Glass and blur"', "Fine on floating chrome with a solid fallback (VDI 8); on every card it's the generated version."),
    "glow-shadow": ("review", 'current-craft §4 "Gradient and glow"', "A glow only on something that emits light, such as a live item. Elsewhere, offset shadows tinted with the neutral hue (VDI 8)."),
    "default-palette": ("review", 'current-craft §4 "Colour"', "A framework's default palette reads as a default. Build ramps for the product in OKLCH (scripts/palette.py)."),
    "side-stripe": ("review", 'current-craft §4 "Colour"', "Fine when it marks a state the user acts on, with a text label too. On every card or callout it's decoration."),
    "oversized-heading": ("review", 'current-craft §4 "Type"', "Fine for one display moment per page. Elsewhere, size headings to their rank (VDI 6.2)."),
    "default-typeface": ("review", 'current-craft §4 "Type"', "Only default faces. Fine on Operate surfaces with a recorded reason; a Persuade surface needs a chosen display face (VDI 6.1)."),
    "tracked-caps": ("review", 'current-craft §4 "Eyebrows and all-caps labels"', "All caps at one level only, 11-12px, tracked +0.05 to +0.12em (VDI 6.3); over every heading it's template chrome."),
    "template-punctuation": ("review", 'current-craft §4 "Eyebrows and all-caps labels"', "Template chrome when everywhere. Prefer line breaks, columns and links that name their destination."),
    "hover-scale": ("review", 'current-craft §4 "Motion"', "One hover signal per interactive element, on its container; a lift on every card is the generated version."),
    "decorative-motion": ("review", 'current-craft §4 "Motion"', "Pulsing, pinging or bouncing elements pull attention. Keep motion for a status that needs it."),
    "type-size-budget": ("review", "VDI 6.2", "Per view: one display-size element at most, and two type sizes above 24px at most. A number is large only when it is the screen's primary information."),
    "shared-exploration-base": ("review", "06-visual-direction §6.3", "Each Gate 2 sample starts from an empty file with its own tokens. Only the separate index.html may link the directions."),
    "image-as-icon": ("review", "VDI 9.2", "A photo at icon size. Anything under about 48px that stands in for an icon uses the icon family; no AI-generated photos in samples or prototypes."),
    "radius-sprawl": ("polish", "VDI 13", "More radius values than the locked token set holds (three, set by element size)."),
    "shadow-sprawl": ("polish", "VDI 13", "More shadows than the locked token set holds (one raised, one floating)."),
    "off-scale-spacing": ("polish", "VDI 13", "Spacing off the locked scale. Use the spacing tokens instead of arbitrary values."),
    "colour-sprawl": ("polish", "VDI 13", "Hard-coded colours outside token definitions. Reference the colour tokens instead."),
    "viewport-height": ("polish", "VDI 7", "vh ignores mobile browser bars, so content hides under them. Use dvh or svh (Tailwind h-dvh, min-h-svh)."),
    "scale-from-zero": ("polish", "VDI 10.3", "Nothing in the real world appears from nothing. Start from scale(0.95) with opacity 0."),
    "pure-black": ("polish", "VDI 5.4", "Pure black is harsh on screens. Use the neutral ramp's dark end for text and dark surfaces (scrims with opacity are fine)."),
}
TIER_ORDER = {"floor": 0, "reflex": 1, "review": 2, "polish": 3}
RULE_NOTES = {name: note for name, (_, _, note) in RULES.items()}

# 07-resource-discovery §7: headless primitives are fine and not reported.
LIBRARIES = [
    (re.compile(r"^(shadcn|shadcn-ui|shadcn-vue|shadcn-svelte)$"), "shadcn/ui: restyle its default look"),
    (re.compile(r"^@radix-ui/themes$"), "Radix Themes: restyle its default look"),
    (re.compile(r"^(lucide|lucide-[\w.-]+|@lucide/[\w.-]+)$"), "Lucide: record why it fits the direction"),
    (re.compile(r"^(@phosphor-icons/[\w.-]+|phosphor-react|phosphor-vue|phosphor-svelte|phosphor-icons)$"),
     "Phosphor Icons: record why it fits the direction"),
]

JS_IMPORT_RES = [
    re.compile(r"""(?:import|export)\s[^'";]*?\sfrom\s*['"]([^'"]+)['"]"""),
    re.compile(r"""import\s*['"]([^'"]+)['"]"""),
    re.compile(r"""import\(\s*['"]([^'"]+)['"]\s*\)"""),
    re.compile(r"""require\(\s*['"]([^'"]+)['"]\s*\)"""),
]
CSS_IMPORT_RE = re.compile(r"""@import\s+(?:url\()?\s*['"]([^'"]+)['"]""")
IMPORT_RES = JS_IMPORT_RES + [CSS_IMPORT_RE]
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
GLASS_FALLBACK_RE = re.compile(r"@supports[^{]*backdrop-filter|prefers-reduced-transparency|supports-\[[^\]]*backdrop-filter", re.I)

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
CUSTOM_PROP_DEF_RE = re.compile(r"(?<![\w-])(--[\w-]+)\s*:\s*([^;{}]+)")
VAR_REF_RE = re.compile(r"var\(\s*(--[\w-]+)\s*(?:,\s*([^()]*))?\)")
TW_TEXT_SIZE_RE = re.compile(r"(?<![\w-])text-(3xl|4xl|5xl|6xl|7xl|8xl|9xl|\[(\d*\.?\d+)(px|rem)\])(?![\w-])")
TW_TEXT_PX = {"3xl": 30, "4xl": 36, "5xl": 48, "6xl": 60, "7xl": 72, "8xl": 96, "9xl": 128}

DIRECTION_FILE_RE = re.compile(r"^direction-[^/\\]*\.html?$", re.I)
LINK_TAG_RE = re.compile(r"<link\b[^>]*>", re.I)
HREF_RE = re.compile(r"""(?<![\w-])href\s*=\s*["']([^"']+)["']""", re.I)
SCRIPT_SRC_RE = re.compile(r"""<script\b[^>]*?(?<![\w-])src\s*=\s*["']([^"']+)["']""", re.I)
ROOT_BLOCK_RE = re.compile(r":root\s*\{([^{}]*)\}")
IMG_TAG_RE = re.compile(r"<img\b[^>]*>", re.I)
IMG_SRC_RE = re.compile(r"""(?<![\w-])src\s*=\s*["']?([^"'\s>]+)""", re.I)
IMG_DIM_ATTR_RE = re.compile(r"""(?<![\w-])(?:width|height)\s*=\s*[{"']?\s*(\d+(?:\.\d+)?)(?:px)?\s*(?=["'\s/>}])""", re.I)
IMG_STYLE_RE = re.compile(r"""(?<![\w-])style\s*=\s*(["'])(.*?)\1""", re.I | re.S)
STYLE_DIM_RE = re.compile(r"(?<![\w-])(?:width|height|inline-size|block-size)\s*:\s*(\d*\.?\d+)(px|rem)\b", re.I)
PHOTO_EXT = (".jpg", ".jpeg", ".webp", ".avif", ".png")

BUZZWORD_PATTERNS = [
    r"unlock (?:the|your) (?:full )?(?:power|potential)", r"\bunleash",
    r"\bsupercharge", r"\brevolutioni[sz]e", r"game[- ]chang", r"next[- ]level", r"cutting[- ]edge",
    r"state[- ]of[- ]the[- ]art", r"best[- ]in[- ]class", r"world[- ]class", r"\bseamless(?:ly)?\b",
    r"\beffortless(?:ly)?\b", r"elevate your", r"\bempower(?:s|ing)?\b", r"transform (?:the way|how) you",
    r"harness the power", r"in today'?s fast[- ]paced", r"\ball[- ]in[- ]one\b", r"one[- ]stop[- ]shop",
    r"streamline your", r"boost your productivity", r"like never before", r"say goodbye to",
    r"look no further", r"the future of \w+", r"\breimagin(?:e|ed|ing)\b", r"to the next level",
    r"built for the modern",
    r"\bnext[- ]gen(?:eration)?\b", r"\bfuture[- ]proof", r"\bindustry[- ]leading\b", r"\bmission[- ]critical\b",
    r"\bsynerg(?:y|ies|ise|ize)\b", r"\belevat(?:e|es|ing) (?:your|the)\b", r"\bunlock (?:new|more|your)\b",
    r"\bquietly trusted by\b", r"\btrusted by (?:thousands|millions)\b",
]
PLACEHOLDER_PATTERNS = [
    r"lorem ipsum", r"dolor sit amet", r"\bjohn doe\b", r"\bjane doe\b", r"\bjohn smith\b",
    r"\bacme(?: (?:inc|corp|co))?\b", r"\byour company\b", r"\bcompany name\b",
]
COPY_RES = [(rule, re.compile("|".join(f"(?:{p})" for p in patterns), re.I))
            for rule, patterns in (("buzzword-copy", BUZZWORD_PATTERNS), ("placeholder-content", PLACEHOLDER_PATTERNS))]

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
    """The review label for a library that 07-resource-discovery §7 asks about, else None."""
    if not name:
        return None
    for pattern, label in LIBRARIES:
        if pattern.match(name):
            return label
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


def resolve_vars(value, props, depth=3):
    """Replace var(--x) with the value of --x defined in the same file, a few levels deep."""
    for _ in range(depth):
        if "var(" not in value:
            break
        value = VAR_REF_RE.sub(lambda v: props.get(v.group(1), v.group(2) or ""), value)
    return value


def local_ref(spec):
    """The path part of a local file reference, or None for remote and inline ones."""
    spec = spec.strip()
    if not spec or spec.startswith(("http:", "https:", "//", "data:", "#", "mailto:", "javascript:")):
        return None
    return spec.split("#")[0].split("?")[0] or None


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
        self.glass_fallback_seen = False
        self.shadcn_path_files = []
        self.saw_components_json = False
        self.motion_hits = []
        self.reduced_motion_seen = False
        self.focus_visible_seen = False
        self.outline_candidates = []
        self.font_faces = set()
        self.font_declared = False
        self.exploration_refs = defaultdict(lambda: defaultdict(set))
        self.exploration_roots = defaultdict(lambda: defaultdict(set))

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
                label = classify_package(name)
                if label:
                    self.add("library-default-look", rel, f'{section} "{name}" ({label})')

    def check_components_json(self, path, rel):
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError:
            return
        if "shadcn" in text:
            self.saw_components_json = True
            self.add("library-default-look", rel, "components.json references shadcn (shadcn/ui project config): restyle its default look")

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

        # libraries to review, via imports and CDN links
        for rx in IMPORT_RES:
            for m in rx.finditer(text):
                label = classify_package(package_name(m.group(1)))
                if label:
                    self.add("library-default-look", loc(m.start()), f'imports "{m.group(1)}" ({label})')
        for m in CDN_RE.finditer(text):
            name = m.group(1)
            name = "@" + name[1:].split("@")[0] if name.startswith("@") else name.split("@")[0]
            label = classify_package(name)
            if label:
                self.add("library-default-look", loc(m.start()), f'loads "{name}" from a CDN ({label})')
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
        if GLASS_FALLBACK_RE.search(text):
            self.glass_fallback_seen = True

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

        # type sizes above 24px in this file (VDI 6.2), with var() resolved against its custom properties
        props = {}
        for m in CUSTOM_PROP_DEF_RE.finditer(text):
            props.setdefault(m.group(1), m.group(2))
        big = {}
        for m in FONT_SIZE_RE.finditer(text):
            sizes = [to_px(v, u) for v, u in LENGTH_RE.findall(resolve_vars(m.group(1), props))]
            if sizes and max(sizes) > 24:
                big.setdefault(round(max(sizes), 1), line_no(m.start()))
        if ext in TEXT_EXT:
            for m in TW_TEXT_SIZE_RE.finditer(text):
                px = TW_TEXT_PX.get(m.group(1)) or to_px(m.group(2), m.group(3))
                if px > 24:
                    big.setdefault(round(px, 1), line_no(m.start()))
        if len(big) > 2:
            listed = ", ".join(f"{size:g}px (line {n})" for size, n in sorted(big.items()))
            self.add("type-size-budget", f"{rel}:{min(big.values())}", f"{len(big)} sizes above 24px: {listed}")

        # photos shown at icon size (VDI 9.2)
        if ext in TEXT_EXT:
            for m in IMG_TAG_RE.finditer(text):
                tag = m.group(0)
                src = IMG_SRC_RE.search(tag)
                if not src or not src.group(1).split("#")[0].split("?")[0].lower().endswith(PHOTO_EXT):
                    continue
                dims = [float(v) for v in IMG_DIM_ATTR_RE.findall(tag)]
                style = IMG_STYLE_RE.search(tag)
                if style:
                    dims += [to_px(v, u) for v, u in STYLE_DIM_RE.findall(style.group(2))]
                if dims and max(dims) <= 48:
                    self.add("image-as-icon", loc(m.start()), " ".join(tag.split())[:90])

        # Gate 2 samples that share a base (06 §6.3), judged across the folder in finish()
        if DIRECTION_FILE_RE.match(os.path.basename(path)):
            folder = os.path.dirname(os.path.abspath(path))
            urls = []
            for tag in LINK_TAG_RE.findall(text):
                href = HREF_RE.search(tag)
                if href and (re.search(r"stylesheet", tag, re.I) or (local_ref(href.group(1)) or "").endswith(".css")):
                    urls.append(href.group(1))
            urls += SCRIPT_SRC_RE.findall(text)
            urls += [m.group(1) for m in CSS_IMPORT_RE.finditer(text)]
            urls += [m.group(1) for rx in JS_IMPORT_RES for m in rx.finditer(text) if m.group(1).startswith((".", "/"))]
            for spec in urls:
                local = local_ref(spec)
                if local:  # site-root paths stay as written; relative ones resolve against the folder
                    key = local if local.startswith("/") else os.path.relpath(os.path.join(folder, local), folder)
                    self.exploration_refs[folder][os.path.normpath(key)].add(rel)
            for m in ROOT_BLOCK_RE.finditer(text):
                body = " ".join(m.group(1).split())
                if "--" in body:
                    self.exploration_roots[folder][body].add(rel)

        # buzzwords and placeholder content
        if ext in TEXT_EXT:
            for rule, rx in COPY_RES:
                per_line = defaultdict(list)
                for m in rx.finditer(text):
                    n = line_no(m.start())
                    line = line_text(n)
                    if is_comment(n) or line.lstrip().startswith(("import ", "export ")):
                        continue
                    per_line[n].append(m.group(0))
                for n, phrases in sorted(per_line.items()):
                    quoted = ", ".join(f'"{p}"' for p in phrases)
                    self.add(rule, f"{rel}:{n}", f"{quoted} in: {line_text(n).strip()[:90]}")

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
        if self.blur_hits and not self.glass_fallback_seen:
            self.add("glass-blur", self.blur_hits[0],
                     f"backdrop blur at {', '.join(self.blur_hits[:5])} with no solid fallback anywhere")
        if len(self.blur_hits) >= 3:
            for where in self.blur_hits:
                self.add("glass-blur", where, "backdrop blur: is this floating chrome?")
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
        for _, refs in sorted(self.exploration_refs.items()):
            for ref, files in sorted(refs.items()):
                if len(files) >= 2:
                    self.add("shared-exploration-base", sorted(files)[0],
                             f"{', '.join(sorted(files))} all load the same local file: {ref}")
        for _, roots in sorted(self.exploration_roots.items()):
            for files in roots.values():
                if len(files) >= 2:
                    self.add("shared-exploration-base", sorted(files)[0],
                             f"identical :root token block in {', '.join(sorted(files))}")
        if self.shadcn_path_files and not self.saw_components_json:
            sample = ", ".join(self.shadcn_path_files[:3])
            self.add("library-default-look", sample,
                     f"{len(self.shadcn_path_files)} file(s) import from '@/components/ui/', the shadcn/ui convention: "
                     "if it's shadcn/ui, check every component is restyled")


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
              "specific to the screen. Review: compare with its row in current-craft.md §4. Polish: fix, or say why not.")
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
