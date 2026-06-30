#!/usr/bin/env python3
"""
Accessibility Color Contrast Checker

This small command-line tool checks whether foreground/background color pairs
meet WCAG contrast standards. It was designed as a tractable course artifact
connecting Python, data handling, logic, and accessibility.
"""

import argparse
import csv
import re
from typing import Tuple, Dict, List

HEX_PATTERN = re.compile(r"^#?[0-9a-fA-F]{6}$")


def normalize_hex(value: str) -> str:
    """Return a normalized #RRGGBB value or raise ValueError."""
    value = value.strip()
    if not HEX_PATTERN.match(value):
        raise ValueError(f"Invalid hex color: {value}. Use format #RRGGBB.")
    if not value.startswith("#"):
        value = "#" + value
    return value.upper()


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    """Convert #RRGGBB to an RGB tuple."""
    hex_color = normalize_hex(hex_color).lstrip("#")
    return tuple(int(hex_color[i:i + 2], 16) for i in (0, 2, 4))


def srgb_to_linear(channel_value: int) -> float:
    """Convert an sRGB channel from 0-255 to linear light value."""
    value = channel_value / 255
    if value <= 0.03928:
        return value / 12.92
    return ((value + 0.055) / 1.055) ** 2.4


def relative_luminance(hex_color: str) -> float:
    """Calculate relative luminance using the WCAG formula."""
    red, green, blue = hex_to_rgb(hex_color)
    return (
        0.2126 * srgb_to_linear(red)
        + 0.7152 * srgb_to_linear(green)
        + 0.0722 * srgb_to_linear(blue)
    )


def contrast_ratio(foreground: str, background: str) -> float:
    """Calculate contrast ratio between two colors."""
    lum1 = relative_luminance(foreground)
    lum2 = relative_luminance(background)
    lighter = max(lum1, lum2)
    darker = min(lum1, lum2)
    return (lighter + 0.05) / (darker + 0.05)


def rating_from_ratio(ratio: float) -> Dict[str, str]:
    """Return WCAG-style pass/fail labels for normal and large text."""
    normal = "PASS" if ratio >= 4.5 else "FAIL"
    large = "PASS" if ratio >= 3.0 else "FAIL"
    aaa_normal = "PASS" if ratio >= 7.0 else "FAIL"
    return {
        "normal_text_AA": normal,
        "large_text_AA": large,
        "normal_text_AAA": aaa_normal,
    }


def check_pair(name: str, foreground: str, background: str) -> Dict[str, str]:
    """Check one color pair and return a result dictionary."""
    fg = normalize_hex(foreground)
    bg = normalize_hex(background)
    ratio = contrast_ratio(fg, bg)
    result = {
        "name": name,
        "foreground": fg,
        "background": bg,
        "contrast_ratio": f"{ratio:.2f}:1",
    }
    result.update(rating_from_ratio(ratio))
    return result


def read_pairs_from_csv(path: str) -> List[Dict[str, str]]:
    """Read rows with name, foreground, background columns from a CSV file."""
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required = {"name", "foreground", "background"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("CSV must include columns: name, foreground, background")
        return [check_pair(row["name"], row["foreground"], row["background"]) for row in reader]


def print_results(results: List[Dict[str, str]]) -> None:
    """Print results in a readable table without external dependencies."""
    headers = [
        "name",
        "foreground",
        "background",
        "contrast_ratio",
        "normal_text_AA",
        "large_text_AA",
        "normal_text_AAA",
    ]
    widths = {header: len(header) for header in headers}
    for row in results:
        for header in headers:
            widths[header] = max(widths[header], len(str(row[header])))

    header_line = " | ".join(header.ljust(widths[header]) for header in headers)
    separator = "-+-".join("-" * widths[header] for header in headers)
    print(header_line)
    print(separator)
    for row in results:
        print(" | ".join(str(row[header]).ljust(widths[header]) for header in headers))


def main() -> None:
    parser = argparse.ArgumentParser(description="Check accessibility color contrast ratios.")
    parser.add_argument("--foreground", "-f", help="Foreground text color, e.g. #FFFFFF")
    parser.add_argument("--background", "-b", help="Background color, e.g. #000000")
    parser.add_argument("--name", "-n", default="manual-check", help="Label for a manual check")
    parser.add_argument("--csv", help="CSV file with columns: name,foreground,background")
    args = parser.parse_args()

    try:
        if args.csv:
            results = read_pairs_from_csv(args.csv)
        elif args.foreground and args.background:
            results = [check_pair(args.name, args.foreground, args.background)]
        else:
            parser.error("Use either --csv or both --foreground and --background.")
        print_results(results)
    except ValueError as error:
        raise SystemExit(f"Error: {error}")


if __name__ == "__main__":
    main()
