# Accessibility Color Contrast Checker

## Project Topic

This project focuses on **accessibility**. The artifact is a small Python command-line tool that checks whether text and background color combinations have enough contrast to be readable.

## What the Tool Does

The program calculates the contrast ratio between two colors using hexadecimal color values such as `#FFFFFF` and `#000000`. It then reports whether the color pair passes common accessibility thresholds for:

- WCAG AA normal text
- WCAG AA large text
- WCAG AAA normal text

This helps designers and developers identify color choices that may exclude users with low vision, color vision differences, or other visual accessibility needs.

## Technical Concepts Used

This project connects several course concepts:

- **Week 1 pseudocode and logic:** the tool uses decision rules to classify each contrast ratio as pass or fail.
- **Week 5 Python:** the artifact is written in Python and uses functions, conditionals, error handling, and command-line arguments.
- **Week 7 data:** the tool can analyze a CSV dataset containing multiple color pairs.
- **Social impact of computing:** the tool shows how technical design choices can affect who can access digital information.

## Files in This Repository

- `contrast_checker.py` — the main Python program
- `sample_colors.csv` — sample color pairs to test
- `PROJECT_BRIEF.md` — one-page project brief
- `PRESENTATION_SCRIPT.md` — five-minute presentation script
- `PROOF_OF_RUN.txt` — sample terminal output showing that the artifact runs

## Requirements

You need Python 3 installed. No external packages are required.

## How to Clone and Run

```bash
git clone https://github.com/YOUR-USERNAME/accessibility-contrast-checker.git
cd accessibility-contrast-checker
python3 contrast_checker.py --csv sample_colors.csv
```

You can also test one color pair manually:

```bash
python3 contrast_checker.py --foreground '#FFFFFF' --background '#005FCC' --name 'White on blue button'
```

On Windows, use `python` instead of `python3` if needed:

```bash
python contrast_checker.py --csv sample_colors.csv
```

## What the User Should Look For

Look at the `normal_text_AA` column first. If it says `FAIL`, that color pair should not be used for regular body text. The `large_text_AA` column shows whether the pair is acceptable for larger text, and the `normal_text_AAA` column shows a stricter accessibility standard.

For example, light gray text on a white background often fails because there is not enough contrast. This demonstrates how a design that looks clean or modern can still create accessibility barriers.

## Example Output

```text
name                | foreground | background | contrast_ratio | normal_text_AA | large_text_AA | normal_text_AAA
--------------------+------------+------------+----------------+----------------+---------------+----------------
Black text on white | #000000    | #FFFFFF    | 21.00:1        | PASS           | PASS          | PASS
Light gray on white | #CCCCCC    | #FFFFFF    | 1.61:1         | FAIL           | FAIL          | FAIL
```
