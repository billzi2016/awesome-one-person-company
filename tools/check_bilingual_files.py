#!/usr/bin/env python3
"""Check that English and Chinese MkDocs pages have matching counterparts."""

from __future__ import annotations

import argparse
from pathlib import Path


LINE_TOLERANCE = 5
LOG_PATH = Path(__file__).with_suffix(".log")


def line_count(path: Path) -> int:
    """Return the number of logical lines in a UTF-8 text file."""
    return len(path.read_text(encoding="utf-8").splitlines())


def chinese_path_for(english_path: Path, english_root: Path, chinese_root: Path) -> Path:
    relative_path = english_path.relative_to(english_root)
    return chinese_root / relative_path.with_suffix(".zh.md")


def english_path_for(chinese_path: Path, english_root: Path, chinese_root: Path) -> Path:
    relative_path = chinese_path.relative_to(chinese_root)
    english_name = relative_path.name.removesuffix(".zh.md") + ".md"
    return english_root / relative_path.with_name(english_name)


def check_pair(english_path: Path, chinese_path: Path) -> str | None:
    english_lines = line_count(english_path)
    chinese_lines = line_count(chinese_path)
    difference = abs(english_lines - chinese_lines)

    if difference > LINE_TOLERANCE:
        return (
            f"Line-count difference is too large: {english_path} ({english_lines} lines) and "
            f"{chinese_path} ({chinese_lines} lines) differ by {difference} lines "
            f"(maximum allowed: {LINE_TOLERANCE})."
        )
    return None


def report(messages: list[str], message: str) -> None:
    """Print a message and retain it for the same-name result log."""
    messages.append(message)
    print(message)


def write_log(messages: list[str]) -> None:
    """Write the complete checker output beside this script."""
    LOG_PATH.write_text("\n".join(messages) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Check bilingual docs/en and docs/zh file pairs and line-count differences."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Awesome project template root (default: the parent of this script's tools directory).",
    )
    args = parser.parse_args()

    english_root = args.root / "docs" / "en"
    chinese_root = args.root / "docs" / "zh"
    errors: list[str] = []
    messages: list[str] = []

    if not english_root.is_dir() or not chinese_root.is_dir():
        report(messages, "Error: docs/en or docs/zh directory was not found.")
        write_log(messages)
        return 1

    english_files = sorted(english_root.rglob("*.md"))
    chinese_files = sorted(chinese_root.rglob("*.zh.md"))

    for english_path in english_files:
        chinese_path = chinese_path_for(english_path, english_root, chinese_root)
        if not chinese_path.is_file():
            errors.append(f"Missing Chinese counterpart: {english_path} -> {chinese_path}")
            continue
        error = check_pair(english_path, chinese_path)
        if error:
            errors.append(error)

    for chinese_path in chinese_files:
        english_path = english_path_for(chinese_path, english_root, chinese_root)
        if not english_path.is_file():
            errors.append(f"Missing English counterpart: {chinese_path} -> {english_path}")

    if errors:
        report(messages, "Bilingual file check failed:")
        for error in errors:
            report(messages, f"- {error}")
        write_log(messages)
        return 1

    report(
        messages,
        f"Bilingual file check passed: {len(english_files)} file pairs exist and "
        f"each line-count difference is within ±{LINE_TOLERANCE} lines.",
    )
    write_log(messages)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
