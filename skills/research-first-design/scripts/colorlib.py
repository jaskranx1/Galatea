"""Small colour toolkit shared by the bundled scripts. Standard library only.

Colours are handled as gamma-encoded sRGB tuples with channels in 0..1.
parse_color() returns (r, g, b, a); most other helpers take (r, g, b).
"""

import math
import re

NAMED_COLORS = {
    "aliceblue": "#f0f8ff", "aqua": "#00ffff", "beige": "#f5f5dc", "black": "#000000",
    "blue": "#0000ff", "blueviolet": "#8a2be2", "brown": "#a52a2a", "chocolate": "#d2691e",
    "coral": "#ff7f50", "cornflowerblue": "#6495ed", "crimson": "#dc143c", "cyan": "#00ffff",
    "darkblue": "#00008b", "darkgray": "#a9a9a9", "darkgreen": "#006400", "darkgrey": "#a9a9a9",
    "darkmagenta": "#8b008b", "darkorange": "#ff8c00", "darkorchid": "#9932cc", "darkred": "#8b0000",
    "darkslateblue": "#483d8b", "darkslategray": "#2f4f4f", "darkslategrey": "#2f4f4f",
    "darkviolet": "#9400d3", "deeppink": "#ff1493", "deepskyblue": "#00bfff", "dimgray": "#696969",
    "dimgrey": "#696969", "dodgerblue": "#1e90ff", "firebrick": "#b22222", "forestgreen": "#228b22",
    "fuchsia": "#ff00ff", "gainsboro": "#dcdcdc", "ghostwhite": "#f8f8ff", "gold": "#ffd700",
    "goldenrod": "#daa520", "gray": "#808080", "green": "#008000", "grey": "#808080",
    "honeydew": "#f0fff0", "hotpink": "#ff69b4", "indigo": "#4b0082", "ivory": "#fffff0",
    "khaki": "#f0e68c", "lavender": "#e6e6fa", "lightblue": "#add8e6", "lightgray": "#d3d3d3",
    "lightgrey": "#d3d3d3", "lightskyblue": "#87cefa", "lightslategray": "#778899",
    "lime": "#00ff00", "linen": "#faf0e6", "magenta": "#ff00ff", "maroon": "#800000",
    "mediumblue": "#0000cd", "mediumorchid": "#ba55d3", "mediumpurple": "#9370db",
    "mediumslateblue": "#7b68ee", "midnightblue": "#191970", "mintcream": "#f5fffa",
    "navy": "#000080", "olive": "#808000", "orange": "#ffa500", "orchid": "#da70d6",
    "pink": "#ffc0cb", "plum": "#dda0dd", "purple": "#800080", "rebeccapurple": "#663399",
    "red": "#ff0000", "royalblue": "#4169e1", "salmon": "#fa8072", "seagreen": "#2e8b57",
    "sienna": "#a0522d", "silver": "#c0c0c0", "skyblue": "#87ceeb", "slateblue": "#6a5acd",
    "slategray": "#708090", "slategrey": "#708090", "snow": "#fffafa", "steelblue": "#4682b4",
    "tan": "#d2b48c", "teal": "#008080", "thistle": "#d8bfd8", "tomato": "#ff6347",
    "turquoise": "#40e0d0", "violet": "#ee82ee", "wheat": "#f5deb3", "white": "#ffffff",
    "whitesmoke": "#f5f5f5", "yellow": "#ffff00", "transparent": "#00000000",
}

_FUNC_RE = re.compile(r"^(rgba?|hsla?|oklch|oklab)\((.*)\)$", re.S)


def _clamp01(x):
    return max(0.0, min(1.0, x))


def _alpha(token):
    token = token.strip()
    if token == "none":
        return 0.0
    if token.endswith("%"):
        return _clamp01(float(token[:-1]) / 100)
    return _clamp01(float(token))


def _hue(token):
    t = token.strip().lower()
    if t == "none":
        return 0.0
    for unit, factor in (("deg", 1.0), ("grad", 0.9), ("turn", 360.0)):
        if t.endswith(unit):
            return (float(t[: -len(unit)]) * factor) % 360
    if t.endswith("rad"):
        return math.degrees(float(t[:-3])) % 360
    return float(t) % 360


def _split_args(inner):
    """Split 'a, b, c, d' or 'a b c / d' into ([a, b, c], d-or-None)."""
    inner = inner.strip()
    alpha = None
    if "/" in inner:
        inner, alpha = inner.split("/", 1)
    parts = [p for p in re.split(r"[\s,]+", inner.strip()) if p]
    if alpha is None and len(parts) == 4:
        alpha = parts.pop()
    return parts, alpha


def _num_or_pct(token, pct_scale):
    """Number, or percentage scaled so that 100% == pct_scale."""
    token = token.strip()
    if token == "none":
        return 0.0
    if token.endswith("%"):
        return float(token[:-1]) / 100 * pct_scale
    return float(token)


def parse_color(value):
    """Parse a CSS colour string into (r, g, b, a), channels 0..1. Raises ValueError."""
    if not isinstance(value, str):
        raise ValueError(f"Not a colour string: {value!r}")
    s = value.strip().lower()
    s = NAMED_COLORS.get(s, s)
    if s.startswith("#"):
        h = s[1:]
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        if len(h) not in (6, 8) or not re.fullmatch(r"[0-9a-f]+", h):
            raise ValueError(f"Invalid hex colour: {value}")
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return (r, g, b, a)

    m = _FUNC_RE.match(s)
    if not m:
        raise ValueError(f"Unsupported colour format: {value}")
    fn, inner = m.group(1), m.group(2)
    parts, alpha = _split_args(inner)
    if len(parts) != 3:
        raise ValueError(f"Expected 3 components in: {value}")
    a = _alpha(alpha) if alpha is not None else 1.0
    try:
        if fn.startswith("rgb"):
            rgb = tuple(_clamp01(_num_or_pct(p, 255) / 255) for p in parts)
            return (*rgb, a)
        if fn.startswith("hsl"):
            h = _hue(parts[0])
            sat = _clamp01(_num_or_pct(parts[1], 100) / 100)
            light = _clamp01(_num_or_pct(parts[2], 100) / 100)
            return (*hsl_to_rgb(h, sat, light), a)
        if fn == "oklch":
            L = _num_or_pct(parts[0], 1.0)
            C = max(0.0, _num_or_pct(parts[1], 0.4))
            H = _hue(parts[2])
            return (*clip(oklch_to_srgb(L, C, H)), a)
        if fn == "oklab":
            L = _num_or_pct(parts[0], 1.0)
            A = _num_or_pct(parts[1], 0.4)
            B = _num_or_pct(parts[2], 0.4)
            return (*clip(oklab_to_srgb(L, A, B)), a)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Could not parse colour {value!r}: {exc}") from None
    raise ValueError(f"Unsupported colour format: {value}")


def to_hex(rgb):
    return "#" + "".join(f"{round(_clamp01(c) * 255):02x}" for c in rgb[:3])


def clip(rgb):
    return tuple(_clamp01(c) for c in rgb)


def composite(fg_rgba, bg_rgb):
    """Alpha-composite fg over an opaque bg in gamma-encoded sRGB (as browsers do)."""
    r, g, b, a = fg_rgba
    return tuple(c * a + bc * (1 - a) for c, bc in zip((r, g, b), bg_rgb))


# --- WCAG 2.x relative luminance and contrast ------------------------------

def _to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _to_gamma(c):
    sign = -1.0 if c < 0 else 1.0
    c = abs(c)
    v = 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
    return sign * v


def relative_luminance(rgb):
    r, g, b = (_to_linear(c) for c in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(rgb1, rgb2):
    l1, l2 = relative_luminance(rgb1), relative_luminance(rgb2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


# --- HSL --------------------------------------------------------------------

def hsl_to_rgb(h, s, l):
    c = (1 - abs(2 * l - 1)) * s
    hp = (h % 360) / 60
    x = c * (1 - abs(hp % 2 - 1))
    if hp < 1:
        r1, g1, b1 = c, x, 0
    elif hp < 2:
        r1, g1, b1 = x, c, 0
    elif hp < 3:
        r1, g1, b1 = 0, c, x
    elif hp < 4:
        r1, g1, b1 = 0, x, c
    elif hp < 5:
        r1, g1, b1 = x, 0, c
    else:
        r1, g1, b1 = c, 0, x
    m = l - c / 2
    return (r1 + m, g1 + m, b1 + m)


def rgb_to_hsl(rgb):
    r, g, b = rgb[:3]
    mx, mn = max(r, g, b), min(r, g, b)
    l = (mx + mn) / 2
    d = mx - mn
    if d == 0:
        return (0.0, 0.0, l)
    denom = 1 - abs(2 * l - 1)
    s = d / denom if denom else 0.0
    if mx == r:
        h = 60 * (((g - b) / d) % 6)
    elif mx == g:
        h = 60 * ((b - r) / d + 2)
    else:
        h = 60 * ((r - g) / d + 4)
    return (h % 360, s, l)


# --- OKLab / OKLCH (Björn Ottosson's reference matrices) ---------------------

def srgb_to_oklab(rgb):
    r, g, b = (_to_linear(c) for c in rgb[:3])
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(v) ** (1 / 3), v) for v in (l, m, s))
    return (
        0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
        1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
        0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_,
    )


def oklab_to_srgb(L, a, b):
    """Returns gamma-encoded sRGB; values may fall outside 0..1 (out of gamut)."""
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return tuple(_to_gamma(c) for c in (r, g, bb))


def srgb_to_oklch(rgb):
    L, a, b = srgb_to_oklab(rgb)
    C = math.hypot(a, b)
    H = math.degrees(math.atan2(b, a)) % 360
    return (L, C, H)


def oklch_to_srgb(L, C, H):
    hr = math.radians(H)
    return oklab_to_srgb(L, C * math.cos(hr), C * math.sin(hr))


def in_gamut(rgb, eps=1e-6):
    return all(-eps <= c <= 1 + eps for c in rgb)


def oklch_to_srgb_in_gamut(L, C, H):
    """OKLCH -> sRGB, reducing chroma (keeping L and H) until the colour fits sRGB."""
    rgb = oklch_to_srgb(L, C, H)
    if in_gamut(rgb):
        return clip(rgb)
    lo, hi = 0.0, C
    for _ in range(30):
        mid = (lo + hi) / 2
        if in_gamut(oklch_to_srgb(L, mid, H)):
            lo = mid
        else:
            hi = mid
    return clip(oklch_to_srgb(L, lo, H))
