#!/usr/bin/env python3
"""Validate the r/sales TakeMeter labeled dataset."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


DATASET_PATH = Path("data/takemeter_labeled_examples.csv")
REQUIRED_COLUMNS = {"text", "label", "notes"}
EXPECTED_LABELS = {
    "tactical_advice",
    "career_experience",
    "opinion_rant",
    "advice_request",
}
MIN_ROWS = 200
MAX_LABEL_SHARE = 0.70


def pct(count: int, total: int) -> float:
    if total == 0:
        return 0.0
    return count / total * 100


def split_counts(total: int) -> tuple[int, int, int]:
    train = round(total * 0.70)
    validation = round(total * 0.15)
    test = total - train - validation
    return train, validation, test


def main() -> int:
    warnings: list[str] = []

    print("r/sales TakeMeter dataset validation")
    print(f"Dataset: {DATASET_PATH}")

    if not DATASET_PATH.exists():
        print(f"NOT READY: missing dataset file: {DATASET_PATH}")
        return 1

    with DATASET_PATH.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        columns = set(reader.fieldnames or [])
        missing_columns = sorted(REQUIRED_COLUMNS - columns)

        if missing_columns:
            warnings.append(f"Missing required columns: {', '.join(missing_columns)}")

        rows = list(reader)

    total_rows = len(rows)
    blank_text_rows = sum(1 for row in rows if not row.get("text", "").strip())
    blank_labels = sum(1 for row in rows if not row.get("label", "").strip())
    labels = [row.get("label", "").strip() for row in rows]
    label_counts = Counter(labels)
    invalid_labels = sorted(label for label in label_counts if label and label not in EXPECTED_LABELS)

    if total_rows < MIN_ROWS:
        warnings.append(f"Dataset has fewer than {MIN_ROWS} rows: {total_rows}")

    if blank_text_rows:
        warnings.append(f"Blank text rows found: {blank_text_rows}")

    if blank_labels:
        warnings.append(f"Blank labels found: {blank_labels}")

    if invalid_labels:
        warnings.append(f"Invalid labels found: {', '.join(invalid_labels)}")

    for label, count in sorted(label_counts.items()):
        if not label:
            continue
        share = count / total_rows if total_rows else 0
        if share > MAX_LABEL_SHARE:
            warnings.append(f"Label '{label}' is more than 70% of the dataset: {pct(count, total_rows):.1f}%")

    print()
    print("Schema")
    print(f"- Columns: {', '.join(reader.fieldnames or [])}")
    print(f"- Required columns present: {'yes' if not missing_columns else 'no'}")

    print()
    print("Counts")
    print(f"- Total rows: {total_rows}")
    print(f"- Blank text rows: {blank_text_rows}")
    print(f"- Blank labels: {blank_labels}")

    print()
    print("Label distribution")
    for label in sorted(EXPECTED_LABELS):
        count = label_counts.get(label, 0)
        print(f"- {label}: {count} ({pct(count, total_rows):.1f}%)")

    extra_blank_count = label_counts.get("", 0)
    if extra_blank_count:
        print(f"- <blank>: {extra_blank_count} ({pct(extra_blank_count, total_rows):.1f}%)")

    for label in invalid_labels:
        count = label_counts[label]
        print(f"- {label}: {count} ({pct(count, total_rows):.1f}%) [invalid]")

    train, validation, test = split_counts(total_rows)
    print()
    print("Approximate 70/15/15 split")
    print(f"- Train: {train}")
    print(f"- Validation: {validation}")
    print(f"- Test: {test}")

    print()
    if warnings:
        print("Warnings")
        for warning in warnings:
            print(f"- {warning}")
        print()
        print("NOT READY")
        return 1

    print("READY")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
