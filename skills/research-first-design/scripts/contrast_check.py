#!/usr/bin/env python3
"""WCAG 2.x contrast checker for design palettes (standard library only).

Examples
  python3 contrast_check.py "#59616B" "#F7F6F3"
  python3 contrast_check.py "#FFFFFF" "#1E5B4F" "#C4B5FD" "#EDE9FE" --usage text
  python3 contrast_check.py --file pairs.json
  python3 contrast_check.py --matrix palette.json
  add --json for machine-readable output

Colour formats: #rgb, #rgba, #rrggbb, #rrggbbaa, rgb()/rgba(), hsl()/hsla(),
oklch(), oklab() and CSS named colours. A semi-transparent foreground is
composited over its background; a semi-transparent background over --base
(white by default).

pairs.json
  [{"fg": "#1f2937", "bg": "#ffffff", "usage": "text", "label": "Body text on page"}, ...]
  usage is optional (default: --usage).

palette.json for --matrix
  {"text": "#1d232b", "muted": "#59616b", "bg": "#f7f6f3", ...}
  or {"foregrounds": {...}, "backgrounds": {...}} to limit the combinations.

Minimum ratios (WCAG 2.2)
  text        4.5  SC 1.4.3 AA, normal text
  large-text  3.0  SC 1.4.3 AA, large text (>= 24px, or >= 18.66px bold)
  ui          3.0  SC 1.4.11 AA, component boundaries, focus indicators, meaningful graphics
  aaa-text    7.0  SC 1.4.6 AAA, normal text
  aaa-large   4.5  SC 1.4.6 AAA, large text
Ratios are compared unrounded (4.499:1 fails 4.5:1), as WCAG requires, and
displayed truncated to two decimals.

For each failing pair the script suggests the nearest passing text colour and
the nearest passing background colour (same OKLCH hue, lightness changed
as little as possible).

Exit codes: 0 all pairs pass their usage, 1 at least one fails, 2 input error.
"""

import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from colorlib import (  # noqa: E402
    composite,
    contrast_ratio,
    oklch_to_srgb_in_gamut,
    parse_color,
    srgb_to_oklch,
    to_hex,
)

THRESHOLDS = {
    "text": 4.5,
    "large-text": 3.0,
    "ui": 3.0,
    "aaa-text": 7.0,
    "aaa-large": 4.5,
}


def fmt_ratio(r):
    return f"{math.floor(r * 100) / 100:.2f}:1"


def resolve(fg_str, bg_str, base_str):
    base = parse_color(base_str)[:3]
    bg = parse_color(bg_str)
    bg_rgb = composite(bg, base) if bg[3] < 1 else bg[:3]
    fg = parse_color(fg_str)
    fg_rgb = composite(fg, bg_rgb) if fg[3] < 1 else fg[:3]
    translucent = fg[3] < 1 or bg[3] < 1
    return fg_rgb, bg_rgb, translucent


def nearest_passing(moving_rgb, fixed_rgb, target):
    """Closest colour to moving_rgb (OKLCH lightness only) that reaches target against fixed_rgb."""
    L0, C0, H0 = srgb_to_oklch(moving_rgb)
    L0 = min(1.0, max(0.0, L0))
    best = None
    for direction in (-1, 1):
        for i in range(1, 1001):
            L = round(L0 + direction * i * 0.001, 6)
            if L < 0 or L > 1:
                break
            hx = to_hex(oklch_to_srgb_in_gamut(L, C0, H0))
            ratio = contrast_ratio(parse_color(hx)[:3], fixed_rgb)
            if ratio >= target:
                cand = (abs(L - L0), hx, ratio)
                if best is None or cand[0] < best[0]:
                    best = cand
                break
    return None if best is None else {"hex": best[1], "ratio": round(best[2], 4)}


def check_pair(fg, bg, usage, label, base, suggest):
    if usage not in THRESHOLDS:
        raise ValueError(f"Unknown usage '{usage}'. Use one of: {', '.join(THRESHOLDS)}")
    fg_rgb, bg_rgb, translucent = resolve(fg, bg, base)
    ratio = contrast_ratio(fg_rgb, bg_rgb)
    need = THRESHOLDS[usage]
    result = {
        "label": label or f"{fg} on {bg}",
        "fg": fg,
        "bg": bg,
        "fg_effective": to_hex(fg_rgb),
        "bg_effective": to_hex(bg_rgb),
        "composited": translucent,
        "ratio": round(ratio, 4),
        "usage": usage,
        "required": need,
        "pass": ratio >= need,
        "levels": {
            "aa_text_4.5": ratio >= 4.5,
            "aa_large_or_ui_3": ratio >= 3.0,
            "aaa_text_7": ratio >= 7.0,
        },
        "suggest_fg": None,
        "suggest_bg": None,
    }
    result["suggested"] = bool(suggest and not result["pass"])
    if result["suggested"]:
        result["suggest_fg"] = nearest_passing(fg_rgb, bg_rgb, need)
        result["suggest_bg"] = nearest_passing(bg_rgb, fg_rgb, need)
    return result


def yes_no(flag):
    return "pass" if flag else "fail"


def print_pairs(results):
    print("| # | Pair | Ratio | Use (minimum) | Result | AA text 4.5 | AA large / UI 3.0 | AAA text 7.0 | Nearest passing fix |")
    print("|---|---|---|---|---|---|---|---|---|")
    for i, r in enumerate(results, 1):
        pair = r["label"]
        if r["composited"]:
            pair += f" (composited: {r['fg_effective']} on {r['bg_effective']})"
        fixes = []
        fg_word = "foreground" if r["usage"] == "ui" else "text"
        if r["suggest_fg"]:
            fixes.append(f"{fg_word} {r['suggest_fg']['hex']} ({fmt_ratio(r['suggest_fg']['ratio'])})")
        if r["suggest_bg"]:
            fixes.append(f"or background {r['suggest_bg']['hex']} ({fmt_ratio(r['suggest_bg']['ratio'])})")
        if fixes:
            fix = " ".join(fixes)
        elif r["pass"]:
            fix = "—"
        elif r.get("suggested"):
            fix = "none found in sRGB"
        else:
            fix = "(suggestions off)"
        lv = r["levels"]
        print(
            f"| {i} | {pair} | {fmt_ratio(r['ratio'])} | {r['usage']} ({r['required']}:1) | "
            f"**{'PASS' if r['pass'] else 'FAIL'}** | {yes_no(lv['aa_text_4.5'])} | "
            f"{yes_no(lv['aa_large_or_ui_3'])} | {yes_no(lv['aaa_text_7'])} | {fix} |"
        )
    failed = sum(1 for r in results if not r["pass"])
    print()
    print(f"{len(results) - failed} of {len(results)} pairs meet their required ratio.")


def run_matrix(path, base, as_json):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    if isinstance(data, dict) and ("foregrounds" in data or "backgrounds" in data):
        fgs = data.get("foregrounds") or {}
        bgs = data.get("backgrounds") or {}
    elif isinstance(data, dict):
        fgs = bgs = data
    else:
        raise ValueError("Palette must be a JSON object of name -> colour")
    rows = []
    for fname, fval in fgs.items():
        for bname, bval in bgs.items():
            if fname == bname and fval == bval:
                continue
            fg_rgb, bg_rgb, _ = resolve(fval, bval, base)
            ratio = contrast_ratio(fg_rgb, bg_rgb)
            rows.append({"fg": fname, "bg": bname, "ratio": round(ratio, 4),
                         "aa_text": ratio >= 4.5, "aa_large_or_ui": ratio >= 3.0, "aaa_text": ratio >= 7.0})
    if as_json:
        print(json.dumps(rows, indent=2))
        return
    lookup = {(r["fg"], r["bg"]): r["ratio"] for r in rows}
    bnames = list(bgs.keys())
    print("Rows: foreground (text/icon). Columns: background. AA = 4.5+ (any text), L/UI = 3.0+ (large text and UI only), fail = below 3.0.")
    print()
    print("| fg \\ bg | " + " | ".join(bnames) + " |")
    print("|---|" + "---|" * len(bnames))
    for fname in fgs:
        cells = []
        for bname in bnames:
            ratio = lookup.get((fname, bname))
            if ratio is None:
                cells.append("—")
                continue
            grade = "AAA" if ratio >= 7 else "AA" if ratio >= 4.5 else "L/UI" if ratio >= 3 else "fail"
            cells.append(f"{math.floor(ratio * 100) / 100:.2f} {grade}")
        print(f"| {fname} | " + " | ".join(cells) + " |")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("colors", nargs="*", help="foreground background pairs")
    parser.add_argument("--usage", default="text", choices=sorted(THRESHOLDS), help="use for positional pairs (default: text)")
    parser.add_argument("--file", help="JSON file with a list of {fg, bg, usage?, label?}")
    parser.add_argument("--matrix", help="JSON palette: check every foreground/background combination")
    parser.add_argument("--base", default="#ffffff", help="colour behind translucent backgrounds (default: #ffffff)")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--no-suggest", action="store_true", help="don't compute nearest passing colours")
    args = parser.parse_args(argv)

    try:
        if args.matrix:
            run_matrix(args.matrix, args.base, args.json)
            return 0

        specs = []
        if len(args.colors) % 2:
            raise ValueError("Colours must come in foreground/background pairs.")
        for i in range(0, len(args.colors), 2):
            specs.append({"fg": args.colors[i], "bg": args.colors[i + 1], "usage": args.usage})
        if args.file:
            with open(args.file, encoding="utf-8") as fh:
                data = json.load(fh)
            if not isinstance(data, list):
                raise ValueError("--file must contain a JSON list of {fg, bg, usage?, label?}")
            for item in data:
                specs.append({"fg": item["fg"], "bg": item["bg"],
                              "usage": item.get("usage", args.usage), "label": item.get("label")})
        if not specs:
            parser.print_help()
            return 2

        results = [check_pair(s["fg"], s["bg"], s["usage"], s.get("label"), args.base, not args.no_suggest)
                   for s in specs]
    except (ValueError, KeyError, OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print_pairs(results)
    return 0 if all(r["pass"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
