#!/usr/bin/env python3
"""Build a colour system from one seed colour (standard library only).

It computes harmony hues, tonal ramps, a tinted neutral ramp and the semantic
roles a product interface needs, then measures the contrast of every pair that
matters. Never pick ramp steps by eye: start from this output, then adjust.

Usage
  python3 palette.py "#2f6fde"
  python3 palette.py "#2f6fde" --harmony split-complementary --status --dark
  python3 palette.py "#c2410c" --pin --css > tokens.css
  python3 palette.py "#2f6fde" --json > palette.json
  python3 contrast_check.py --matrix palette-matrix.json   (write the "matrix" key of the JSON)

Harmonies (hue angles in OKLCH, a perceptual colour space)
  monochromatic         the seed hue only (default)
  analogous             seed, -30, +30
  complementary         seed, +180
  split-complementary   seed, +150, +210
  triadic               seed, +120, +240
  tetradic              seed, +90, +180, +270 (a square on the wheel)

These are starting points, not rules. OKLCH hue angles differ from a painter's
red-yellow-blue wheel and from HSL: the complement of red here is a blue-green,
not green. Keep the interface chrome to the neutral ramp and one accent. Use the
other harmony hues for data visualisation, illustration and the one or two rich
moments the direction names (references/visual-design-intelligence.md, Colour).

How the ramps are built (references/visual-design-intelligence.md, Colour)
  - Lightness is set in OKLCH L, finer at the light end (50-200 about 0.04-0.05
    apart, mid-ramp 0.07-0.09), and stops short of pure white and black.
  - Hue is constant along each ramp.
  - Each step takes the same share of the most chroma its hue can reach in
    sRGB at that lightness, tapering toward the dark end. Chroma therefore
    peaks mid-ramp, and a yellow and a blue at the same step read as equally
    vivid. The share comes from the seed, so a muted brand gets muted ramps.
  - The seed snaps to the nearest step (--pin keeps it exact instead).
  - A solid fill keeps the seed's own step when its text passes 4.5:1. If
    white text needs a darker step that is much duller (teals, cyans), or the
    hue is an amber, yellow or lime (they turn brown or olive when darkened),
    the fill keeps the vivid step and takes dark text instead.

Exit codes: 0 every checked pair passes, 1 a pair fails, 2 input error.
"""

import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from colorlib import (  # noqa: E402
    contrast_ratio,
    in_gamut,
    oklch_to_srgb,
    oklch_to_srgb_in_gamut,
    parse_color,
    srgb_to_oklab,
    srgb_to_oklch,
    to_hex,
)

STEPS = ["50", "100", "200", "300", "400", "500", "600", "700", "800", "900", "950"]
L_TARGETS = [0.975, 0.935, 0.885, 0.815, 0.725, 0.635, 0.550, 0.470, 0.395, 0.315, 0.235]
# Share of the gamut's maximum chroma per step (calibrated against Tailwind v4 blue).
CHROMA_PROFILE = [0.95, 0.95, 0.97, 1.00, 1.00, 1.00, 1.00, 0.86, 0.72, 0.60, 0.50]
# Neutral tint per step, as a share of --neutral-chroma; never above a quarter of the gamut maximum.
NEUTRAL_PROFILE = [0.40, 0.55, 0.70, 0.85, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00]

HARMONIES = {
    "monochromatic": [0],
    "analogous": [0, -30, 30],
    "complementary": [0, 180],
    "split-complementary": [0, 150, 210],
    "triadic": [0, 120, 240],
    "tetradic": [0, 90, 180, 270],
}

STATUS_HUES = {"danger": 27.0, "warning": 75.0, "success": 150.0, "info": 245.0}
# Hues (OKLCH degrees) that read as brown or olive when darkened enough for white text.
MUDDY_WHEN_DARK = (60.0, 125.0)

TEXT_MIN, UI_MIN = 4.5, 3.0
WHITE = (1.0, 1.0, 1.0)


def max_chroma(L, H):
    """Highest OKLCH chroma that still fits sRGB at this lightness and hue."""
    lo, hi = 0.0, 0.4
    for _ in range(28):
        mid = (lo + hi) / 2
        if in_gamut(oklch_to_srgb(L, mid, H)):
            lo = mid
        else:
            hi = mid
    return lo


def hue_distance(a, b):
    d = abs(a - b) % 360
    return min(d, 360 - d)


def delta_e(rgb1, rgb2):
    """Euclidean distance in OKLab, times 100 (about 2 is a just-noticeable difference)."""
    a = srgb_to_oklab(rgb1)
    b = srgb_to_oklab(rgb2)
    return 100 * math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def build_ramp(hue, vividness):
    """One tonal ramp: list of dicts with step, rgb, hex and OKLCH values."""
    ramp = []
    for step, L, profile in zip(STEPS, L_TARGETS, CHROMA_PROFILE):
        C = vividness * profile * max_chroma(L, hue)
        rgb = oklch_to_srgb_in_gamut(L, C, hue)
        ramp.append(swatch(step, rgb))
    return ramp


def build_neutral(hue, chroma):
    ramp = []
    for step, L, profile in zip(STEPS, L_TARGETS, NEUTRAL_PROFILE):
        C = min(chroma * profile, 0.25 * max_chroma(L, hue))
        rgb = oklch_to_srgb_in_gamut(L, C, hue)
        ramp.append(swatch(step, rgb))
    return ramp


def swatch(step, rgb):
    L, C, H = srgb_to_oklch(rgb)
    return {"step": step, "rgb": rgb, "hex": to_hex(rgb), "L": L, "C": C, "H": H if C > 1e-4 else 0.0}


def oklch_text(s):
    return "oklch({:.3f} {:.3f} {:.1f})".format(s["L"], s["C"], s["H"])


def by_step(ramp, step):
    return next(s for s in ramp if s["step"] == step)


def lightest_passing(ramp, against, minimum, from_index=0):
    """Lightest step (from the light end) that reaches `minimum` against `against`."""
    for s in ramp[from_index:]:
        if contrast_ratio(s["rgb"], against) >= minimum:
            return s
    return ramp[-1]


def darkest_passing(ramp, against, minimum):
    """Darkest step (from the dark end) that reaches `minimum` against `against`."""
    for s in reversed(ramp):
        if contrast_ratio(s["rgb"], against) >= minimum:
            return s
    return ramp[0]


def choose_fill(ramp, dark, prefer):
    """Solid-fill step and the text that goes on it.

    Keep the preferred step when white text passes 4.5:1 on it. Otherwise
    move darker to the first step where white text passes, unless that step
    keeps less than 80% of the chroma, or the hue turns brown or olive when
    darkened: then use dark text on the most vivid step where it passes.
    Returns (fill_swatch, text_swatch, reason).
    """
    white = {"token": "white", "hex": "#ffffff", "rgb": WHITE}
    p = ramp[prefer]
    if contrast_ratio(WHITE, p["rgb"]) >= TEXT_MIN:
        return p, white, "white text passes on the preferred step"
    white_step = next((s for s in ramp[prefer + 1:] if contrast_ratio(WHITE, s["rgb"]) >= TEXT_MIN), None)
    dark_steps = [s for s in ramp[3:9] if contrast_ratio(dark["rgb"], s["rgb"]) >= TEXT_MIN]
    vivid_dark = max(dark_steps, key=lambda s: s["C"]) if dark_steps else None
    if contrast_ratio(dark["rgb"], p["rgb"]) >= TEXT_MIN:
        vivid_dark = p
    muddy = MUDDY_WHEN_DARK[0] <= p["H"] <= MUDDY_WHEN_DARK[1] and p["C"] > 0.03
    keeps_vividness = vivid_dark is None or white_step is not None and white_step["C"] >= 0.8 * vivid_dark["C"]
    if white_step is not None and keeps_vividness and not (muddy and vivid_dark is not None):
        return white_step, white, "white text needs a darker step"
    if vivid_dark is not None:
        return vivid_dark, dark, "white text only passes on a much duller step, so the fill takes dark text"
    return ramp[-1], white, "no step passes; check the seed"


def check(label, fg, bg, minimum, usage):
    ratio = contrast_ratio(fg["rgb"], bg["rgb"])
    return {
        "pair": label,
        "fg": fg["hex"],
        "bg": bg["hex"],
        "ratio": ratio,
        "usage": usage,
        "minimum": minimum,
        "pass": ratio >= minimum,
    }


def named(ramp_name, s):
    return dict(s, token="{}-{}".format(ramp_name, s["step"]))


def light_roles(neutral, accent, prefer):
    page = named("neutral", by_step(neutral, "50"))
    subtle = named("neutral", by_step(neutral, "100"))
    white = {"token": "white", "hex": "#ffffff", "rgb": WHITE}
    text = named("neutral", by_step(neutral, "900"))
    muted = named("neutral", lightest_passing(neutral, subtle["rgb"], TEXT_MIN, 3))
    border_subtle = named("neutral", by_step(neutral, "200"))
    # Text, borders and rings are chosen against bg-subtle, the darkest light background,
    # so they pass on the page and on white surfaces too.
    border_strong = named("neutral", lightest_passing(neutral, subtle["rgb"], UI_MIN, 2))
    dark_text = named("neutral", by_step(neutral, "950"))
    fill_s, on_s, _ = choose_fill(accent, dark_text, prefer)
    fill = named("accent", fill_s)
    on_fill = on_s if on_s.get("token") == "white" else dark_text
    fill_hover = named("accent", hover_step(accent, fill_s, on_fill))
    accent_text = named("accent", lightest_passing(accent, subtle["rgb"], TEXT_MIN, 3))
    focus = named("accent", lightest_passing(accent, subtle["rgb"], UI_MIN, 3))
    accent_subtle = named("accent", by_step(accent, "100"))
    roles = {
        "bg-page": page, "bg-subtle": subtle, "surface": white,
        "text": text, "text-muted": muted,
        "border-subtle": border_subtle, "border-strong": border_strong,
        "accent-fill": fill, "accent-fill-hover": fill_hover, "on-accent": on_fill,
        "accent-text": accent_text, "accent-subtle-bg": accent_subtle, "focus-ring": focus,
    }
    checks = [
        check("text on bg-page", text, page, TEXT_MIN, "text"),
        check("text-muted on bg-page", muted, page, TEXT_MIN, "text"),
        check("text-muted on bg-subtle", muted, subtle, TEXT_MIN, "text"),
        check("text-muted on surface", muted, white, TEXT_MIN, "text"),
        check("border-strong (input outline) on bg-page", border_strong, page, UI_MIN, "ui"),
        check("border-strong (input outline) on bg-subtle", border_strong, subtle, UI_MIN, "ui"),
        check("border-strong (input outline) on surface", border_strong, white, UI_MIN, "ui"),
        check("on-accent on accent-fill", on_fill, fill, TEXT_MIN, "text"),
        check("on-accent on accent-fill-hover", on_fill, fill_hover, TEXT_MIN, "text"),
        check("accent-text (links) on bg-page", accent_text, page, TEXT_MIN, "text"),
        check("accent-text (links) on bg-subtle", accent_text, subtle, TEXT_MIN, "text"),
        check("accent-text (links) on surface", accent_text, white, TEXT_MIN, "text"),
        check("focus-ring on bg-page", focus, page, UI_MIN, "ui"),
        check("focus-ring on bg-subtle", focus, subtle, UI_MIN, "ui"),
    ]
    return roles, checks


def hover_step(ramp, fill, on_text):
    """The adjacent step for hover: darker under white text, lighter under dark text, if the text still passes."""
    i = STEPS.index(fill["step"])
    j = i + 1 if on_text["hex"] == "#ffffff" else i - 1
    if 0 <= j < len(ramp) and contrast_ratio(on_text["rgb"], ramp[j]["rgb"]) >= TEXT_MIN:
        return ramp[j]
    return fill


def dark_roles(neutral, accent_dark, prefer):
    page = named("neutral", by_step(neutral, "950"))
    raised = named("neutral", by_step(neutral, "900"))
    text = named("neutral", by_step(neutral, "50"))
    muted = named("neutral", darkest_passing(neutral, raised["rgb"], TEXT_MIN))
    border_subtle = named("neutral", by_step(neutral, "800"))
    border_strong = named("neutral", darkest_passing(neutral, raised["rgb"], UI_MIN))
    dark_text = named("neutral", by_step(neutral, "950"))
    fill_s, on_s, _ = choose_fill(accent_dark, dark_text, prefer)
    # The fill must also separate from the dark page (3:1); move lighter until it does.
    i = STEPS.index(fill_s["step"])
    while contrast_ratio(fill_s["rgb"], page["rgb"]) < UI_MIN and i > 3:
        i -= 1
        fill_s = accent_dark[i]
        on_s = dark_text if contrast_ratio(dark_text["rgb"], fill_s["rgb"]) >= contrast_ratio(WHITE, fill_s["rgb"]) else on_s
    fill = named("accent-dark", fill_s)
    on_fill = on_s if on_s.get("token") == "white" else dark_text
    # Chosen against the raised surface, the lighter dark background, so they pass on both.
    accent_text = named("accent-dark", darkest_passing(accent_dark, raised["rgb"], TEXT_MIN))
    focus = named("accent-dark", darkest_passing(accent_dark, raised["rgb"], UI_MIN))
    roles = {
        "bg-page": page, "surface": raised, "text": text, "text-muted": muted,
        "border-subtle": border_subtle, "border-strong": border_strong,
        "accent-fill": fill, "on-accent": on_fill, "accent-text": accent_text, "focus-ring": focus,
    }
    checks = [
        check("text on bg-page", text, page, TEXT_MIN, "text"),
        check("text-muted on surface", muted, raised, TEXT_MIN, "text"),
        check("text-muted on bg-page", muted, page, TEXT_MIN, "text"),
        check("border-strong (input outline) on surface", border_strong, raised, UI_MIN, "ui"),
        check("on-accent on accent-fill", on_fill, fill, TEXT_MIN, "text"),
        check("accent-fill against bg-page", fill, page, UI_MIN, "ui"),
        check("accent-text (links) on bg-page", accent_text, page, TEXT_MIN, "text"),
        check("accent-text (links) on surface", accent_text, raised, TEXT_MIN, "text"),
        check("focus-ring on bg-page", focus, page, UI_MIN, "ui"),
        check("focus-ring on surface", focus, raised, UI_MIN, "ui"),
    ]
    return roles, checks


def status_roles(name, ramp, page, dark_text):
    bg = named(name, by_step(ramp, "50"))
    border = named(name, by_step(ramp, "200"))
    fill_s, on_s, _ = choose_fill(ramp, dark_text, 5)
    fill = named(name, fill_s)
    on_fill = on_s if on_s.get("token") == "white" else dark_text
    text = named(name, lightest_passing(ramp, bg["rgb"], TEXT_MIN, 4))
    roles = {name + "-bg": bg, name + "-border": border, name + "-fill": fill,
             "on-" + name: on_fill, name + "-text": text}
    checks = [
        check(name + "-text on " + name + "-bg", text, bg, TEXT_MIN, "text"),
        check(name + "-text on bg-page", text, page, TEXT_MIN, "text"),
        check("on-" + name + " on " + name + "-fill", on_fill, fill, TEXT_MIN, "text"),
    ]
    return roles, checks


def parse_args(argv):
    p = argparse.ArgumentParser(
        description="Build harmony hues, tonal ramps, a tinted neutral ramp and checked semantic roles from one seed colour.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Harmonies" + __doc__.split("Harmonies", 1)[1].split("Exit codes", 1)[0],
    )
    p.add_argument("seed", help='The brand or accent colour, e.g. "#2f6fde" or "oklch(0.55 0.18 262)"')
    p.add_argument("--harmony", choices=sorted(HARMONIES), default="monochromatic")
    p.add_argument("--neutral-chroma", type=float, default=0.010,
                   help="Tint of the neutral ramp toward the seed hue (OKLCH chroma; 0 = pure grey; 0.005-0.02 typical)")
    p.add_argument("--neutral-hue", type=float, default=None, help="Tint the neutrals toward another hue (degrees)")
    p.add_argument("--vividness", type=float, default=None,
                   help="Override the seed's relative vividness (0-1) for every ramp")
    p.add_argument("--pin", action="store_true", help="Keep the seed exact at its nearest step instead of snapping it")
    p.add_argument("--status", action="store_true", help="Add danger, warning, success and info ramps and roles")
    p.add_argument("--dark", action="store_true", help="Add dark-appearance roles (accent a little less vivid)")
    out = p.add_mutually_exclusive_group()
    out.add_argument("--css", action="store_true", help="Print CSS custom properties")
    out.add_argument("--json", action="store_true", help="Print JSON (includes a contrast_check.py --matrix block)")
    return p.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    try:
        parsed = parse_color(args.seed)
    except ValueError:
        parsed = None
    if parsed is None:
        print("error: can't read the colour {!r}. Use hex, rgb(), hsl(), oklch() or a CSS name.".format(args.seed),
              file=sys.stderr)
        return 2
    seed_rgb = parsed[:3]
    sL, sC, sH = srgb_to_oklch(seed_rgb)
    notes = []
    achromatic = sC < 0.03
    if achromatic:
        notes.append("The seed is nearly neutral (chroma {:.3f}), so its hue is unstable: the neutrals stay untinted "
                     "and hue warnings are skipped. Pass a more saturated seed, or an oklch() seed with the hue you "
                     "mean.".format(sC))
    nearest = min(range(len(STEPS)), key=lambda i: abs(L_TARGETS[i] - sL))
    if args.vividness is not None:
        vivid = args.vividness
    else:
        vivid = sC / max(max_chroma(sL, sH) * CHROMA_PROFILE[nearest], 1e-6)
    vivid = max(0.0, min(1.0, vivid))

    hues = [(sH + offset) % 360 for offset in HARMONIES[args.harmony]]
    names = ["accent"] + ["support-{}".format(i) for i in range(1, len(hues))]
    ramps = {name: build_ramp(h, vivid) for name, h in zip(names, hues)}
    snapped = ramps["accent"][nearest]
    seed_info = {
        "hex": to_hex(seed_rgb), "oklch": "oklch({:.3f} {:.3f} {:.1f})".format(sL, sC, sH),
        "relative_vividness": round(vivid, 3), "nearest_step": STEPS[nearest],
        "snapped_hex": snapped["hex"], "delta_e": round(delta_e(seed_rgb, snapped["rgb"]), 2),
        "pinned": bool(args.pin),
    }
    if args.pin:
        ramps["accent"][nearest] = swatch(STEPS[nearest], seed_rgb)
        notes.append("The seed is pinned at accent-{}; the steps next to it are spaced slightly unevenly.".format(STEPS[nearest]))

    n_hue = args.neutral_hue if args.neutral_hue is not None else sH
    n_chroma = 0.0 if achromatic and args.neutral_hue is None else max(0.0, args.neutral_chroma)
    neutral = build_neutral(n_hue, n_chroma)

    prefer = max(3, min(8, nearest))
    roles, checks = light_roles(neutral, ramps["accent"], prefer)
    fill_step = roles["accent-fill"]["step"]
    keep_brand = ("Keep the exact brand colour for large display moments and illustration, and say so in the "
                  "design system; never quietly change the brand itself.")
    if nearest != prefer:
        notes.append("The seed sits at step {}, too {} to read as a solid fill, so fills use accent-{}. {}".format(
            STEPS[nearest], "light" if nearest < prefer else "dark", fill_step, keep_brand))
    elif fill_step != STEPS[nearest]:
        notes.append("The seed's own step ({}) can't carry 4.5:1 text as a solid fill, so fills use accent-{}. "
                     "{}".format(STEPS[nearest], fill_step, keep_brand))
    if roles["on-accent"]["token"] != "white":
        notes.append("Fills in this hue take dark text (neutral-950): white text only passes on a much duller step.")

    status = {}
    if args.status:
        page = roles["bg-page"]
        dark_text = named("neutral", by_step(neutral, "950"))
        for name, base in STATUS_HUES.items():
            distance = hue_distance(base, sH)
            if achromatic:
                pass
            elif name == "info" and distance < 30:
                notes.append("Info (hue {:.0f}) is within 30 degrees of the accent ({:.0f}). Many systems use the "
                             "accent ramp for info; otherwise keep info visibly different.".format(base, sH))
            elif distance < 15:
                notes.append("{} (hue {:.0f}) sits within 15 degrees of the accent ({:.0f}). Give that state a distinct "
                             "treatment too (an icon and a label, or an outlined style), or it reads as the primary "
                             "action.".format(name.capitalize(), base, sH))
            ramp = build_ramp(base, max(vivid, 0.7))
            ramps[name] = ramp
            s_roles, s_checks = status_roles(name, ramp, page, dark_text)
            status.update(s_roles)
            checks.extend(s_checks)

    dark = None
    if args.dark:
        accent_dark = build_ramp(sH, vivid * 0.85)
        ramps["accent-dark"] = accent_dark
        d_roles, d_checks = dark_roles(neutral, accent_dark, max(3, min(6, nearest)))
        dark = {"roles": d_roles, "checks": d_checks}

    all_checks = checks + (dark["checks"] if dark else [])
    failed = [c for c in all_checks if not c["pass"]]

    if args.json:
        print_json(seed_info, args, hues, names, neutral, ramps, roles, status, dark, all_checks, notes)
    elif args.css:
        print_css(seed_info, args, neutral, ramps, roles, status, dark)
    else:
        print_report(seed_info, args, hues, names, neutral, ramps, roles, status, dark, checks, notes)
    return 1 if failed else 0


def role_value(r):
    return {"token": r["token"], "hex": r["hex"]}


def print_json(seed_info, args, hues, names, neutral, ramps, roles, status, dark, checks, notes):
    def ramp_json(ramp):
        return {s["step"]: {"hex": s["hex"], "oklch": oklch_text(s)} for s in ramp}

    data = {
        "seed": seed_info,
        "harmony": {"type": args.harmony, "hues": {n: round(h, 1) for n, h in zip(names, hues)}},
        "ramps": dict({"neutral": ramp_json(neutral)}, **{k: ramp_json(v) for k, v in ramps.items()}),
        "roles": {"light": {k: role_value(v) for k, v in dict(roles, **status).items()}},
        "checks": [dict(c, ratio=round(c["ratio"], 2)) for c in checks],
        "notes": notes,
    }
    if dark:
        data["roles"]["dark"] = {k: role_value(v) for k, v in dark["roles"].items()}
    fgs = {k: roles[k]["hex"] for k in ("text", "text-muted", "accent-text", "border-strong", "focus-ring")}
    bgs = {k: roles[k]["hex"] for k in ("bg-page", "bg-subtle", "surface")}
    data["matrix"] = {"foregrounds": fgs, "backgrounds": bgs}
    print(json.dumps(data, indent=2))


def print_css(seed_info, args, neutral, ramps, roles, status, dark):
    lines = ["/* palette.py {} --harmony {}{} | seed {} = {} (nearest step {}, {}) */".format(
        seed_info["hex"], args.harmony, " --pin" if args.pin else "", seed_info["hex"], seed_info["oklch"],
        seed_info["nearest_step"], "pinned" if args.pin else "snapped, dE {}".format(seed_info["delta_e"]))]
    lines.append(":root {")
    for name, ramp in [("neutral", neutral)] + [(k, v) for k, v in ramps.items() if k != "accent-dark"]:
        for s in ramp:
            lines.append("  --{}-{}: {}; /* {} */".format(name, s["step"], s["hex"], oklch_text(s)))
    lines.append("")
    for role, r in dict(roles, **status).items():
        value = "var(--{})".format(r["token"]) if r["token"] != "white" else "#ffffff"
        lines.append("  --color-{}: {};".format(role, value))
    lines.append("}")
    if dark:
        lines.append("")
        lines.append("/* Dark appearance: one switching mechanism only. Swap this media query for a class or")
        lines.append("   data attribute if users can override the system setting. */")
        lines.append("@media (prefers-color-scheme: dark) {")
        lines.append("  :root {")
        lines.append("    color-scheme: dark;")
        for s in ramps["accent-dark"]:
            lines.append("    --accent-dark-{}: {};".format(s["step"], s["hex"]))
        for role, r in dark["roles"].items():
            value = "var(--{})".format(r["token"]) if r["token"] != "white" else "#ffffff"
            lines.append("    --color-{}: {};".format(role, value))
        lines.append("  }")
        lines.append("}")
    print("\n".join(lines))


def print_report(seed_info, args, hues, names, neutral, ramps, roles, status, dark, checks, notes):
    print("Seed {} = {} · relative vividness {} · nearest step {} ({})".format(
        seed_info["hex"], seed_info["oklch"], seed_info["relative_vividness"], seed_info["nearest_step"],
        "pinned" if args.pin else "snapped to {}, dE {}".format(seed_info["snapped_hex"], seed_info["delta_e"])))
    print("Harmony: {} -> {}".format(args.harmony, ", ".join(
        "{} {:.0f}°".format(n, h) for n, h in zip(names, hues))))
    print()
    cols = [("neutral", neutral)] + [(k, v) for k, v in ramps.items()]
    width = 10
    print("step  " + "".join(name[:width - 1].ljust(width) for name, _ in cols))
    for i, step in enumerate(STEPS):
        print(step.ljust(6) + "".join(ramp[i]["hex"].ljust(width) for _, ramp in cols))
    print("      L " + " ".join("{:.3f}".format(L) for L in L_TARGETS))
    print()

    def show(title, role_map, check_list):
        print(title)
        for role, r in role_map.items():
            print("  {:<20} {:<16} {}".format(role, r["token"], r["hex"]))
        print("  Checks:")
        for c in check_list:
            print("    {:<5} {:>6.2f}:1  (needs {:.1f}, {})  {}".format(
                "PASS" if c["pass"] else "FAIL", math.floor(c["ratio"] * 100) / 100, c["minimum"], c["usage"], c["pair"]))
        print()

    show("Semantic roles, light", dict(roles, **status), checks)
    if dark:
        show("Semantic roles, dark (accent a little less vivid; tune by eye after rendering)", dark["roles"], dark["checks"])

    print("Notes")
    base_notes = [
        "Chrome is the neutral ramp plus one accent. Use support and status hues only where they carry meaning: "
        "data series, states, illustration, the one or two rich moments.",
        "Render the roles in a real screen before you approve them; a palette that passes can still feel wrong.",
        "Record the seed, harmony and flags in the design-system notes so the palette can be regenerated.",
    ]
    for n in notes + base_notes:
        print("  - " + n)


if __name__ == "__main__":
    sys.exit(main())
