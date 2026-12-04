#!/usr/bin/env python3
"""WCAG 2.x contrast checker for chart colors.

Usage:
  python3 contrast_check.py "#D55E00" "#FFFFFF"          # one pair
  python3 contrast_check.py --palette palettes.json       # every role in palettes.json vs its background
Thresholds: text 4.5:1 (AA), large text 3:1, graphical objects / chart marks 3:1 (WCAG 1.4.11).
Standard library only. Exit code 1 if any checked pair fails its threshold.
"""
import json
import sys


def _channel(c: float) -> float:
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _channel(r) + 0.7152 * _channel(g) + 0.0722 * _channel(b)


def ratio(fg: str, bg: str) -> float:
    l1, l2 = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def main(argv: list[str]) -> int:
    if len(argv) == 3 and argv[1] != "--palette":
        r = ratio(argv[1], argv[2])
        print(f"{argv[1]} on {argv[2]}: {r:.2f}:1  text AA {'ok' if r >= 4.5 else 'FAIL'} | marks {'ok' if r >= 3 else 'FAIL'}")
        return 0 if r >= 3 else 1
    if len(argv) == 3 and argv[1] == "--palette":
        data = json.load(open(argv[2], encoding="utf-8"))
        failed = False
        for role in data["roles"]:
            r = ratio(role["hex"], data["background"])
            need = role.get("min_contrast", 3.0)
            ok = r >= need
            failed |= not ok
            print(f"{role['name']:<22} {role['hex']}  {r:5.2f}:1  need {need}:1  {'ok' if ok else 'FAIL'}")
        return 1 if failed else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
