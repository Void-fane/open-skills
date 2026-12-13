#!/usr/bin/env python3
"""Measure the numbers the aesthetic gate judges by.

Usage: python3 measure.py image1.png [image2.png ...]
Requires Pillow (pip install Pillow). No other dependencies.

Definitions (sample: longest side scaled to 400px, aspect kept):
- mean lightness: mean HSL lightness, 0-100
- mean saturation: mean HSL saturation, 0-100
- white share: pixels with R, G, B all > 240
- near-black share: pixels with R, G, B all < 15
- warm-accent share: pixels with HSL saturation > 40 and hue in
  red/orange/yellow range (< 70 degrees or > 330 degrees)

作者以及个人助手小光共同编写。
"""
import colorsys
import sys

from PIL import Image


def measure(path):
    im = Image.open(path).convert("RGB")
    im.thumbnail((400, 400))
    pixels = list(im.getdata())
    n = len(pixels)
    lightness = saturation = 0.0
    white = near_black = warm = 0
    for r, g, b in pixels:
        h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        lightness += l
        saturation += s
        if r > 240 and g > 240 and b > 240:
            white += 1
        if r < 15 and g < 15 and b < 15:
            near_black += 1
        hue_deg = h * 360
        if s > 0.40 and (hue_deg < 70 or hue_deg > 330):
            warm += 1
    return {
        "mean_lightness": lightness / n * 100,
        "mean_saturation": saturation / n * 100,
        "white_share": white / n * 100,
        "near_black_share": near_black / n * 100,
        "warm_accent_share": warm / n * 100,
    }


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    for path in argv[1:]:
        m = measure(path)
        print(
            f"{path}: lightness {m['mean_lightness']:.1f}, "
            f"saturation {m['mean_saturation']:.1f}, "
            f"white {m['white_share']:.1f}%, "
            f"near-black {m['near_black_share']:.1f}%, "
            f"warm accent {m['warm_accent_share']:.1f}%"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
