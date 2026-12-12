"""Build a balanced, PII-free dataset for Telegram scam detection evaluation.

Combines:
1. 180 rows sampled from the UCI SMS Spam Collection (Almeida et al., 2011)
   using a fixed random seed (42), tagged ``SMS-Adapted`` (90 Scam / 90 Not Scam).
2. 80 curated Telegram-native messages grounded in public cybersecurity
   awareness examples and benign Telegram chat patterns, tagged
   ``Telegram-Native`` (40 Scam / 40 Not Scam).

Outputs ``Dataset/dataset.csv`` with columns: ``id,text,label,source_slice``.
"""

from __future__ import annotations

import csv
import json
import random
import re
from pathlib import Path
from typing import Final

RANDOM_SEED: Final[int] = 42
SMS_PER_CLASS: Final[int] = 90
TELEGRAM_PER_CLASS: Final[int] = 40

REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
UCI_SMS_PATH: Final[Path] = (
    REPO_ROOT / "Dataset" / "raw" / "uci_sms" / "SMSSpamCollection"
)
TELEGRAM_CURATED_PATH: Final[Path] = (
    REPO_ROOT / "Dataset" / "raw" / "telegram_native_curated.json"
)
OUTPUT_CSV_PATH: Final[Path] = REPO_ROOT / "Dataset" / "dataset.csv"

EMAIL_RE: Final[re.Pattern[str]] = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+(?:\.[A-Za-z]{2,}|\.)"
)
PHONE_RE: Final[re.Pattern[str]] = re.compile(
    r"(?:(?<!\w)\+?\d[\d\s\-().]{6,}\d(?!\w)|\d{8,})"
)
WHITESPACE_RE: Final[re.Pattern[str]] = re.compile(r"\s+")


def scrub_pii(text: str) -> str:
    """Redact potential email addresses and phone numbers while normalizing space."""
    cleaned = EMAIL_RE.sub("[REDACTED_EMAIL]", text)
    cleaned = PHONE_RE.sub("[REDACTED_PHONE]", cleaned)
    cleaned = WHITESPACE_RE.sub(" ", cleaned).strip()
    return cleaned


def load_uci_sms(path: Path) -> tuple[list[str], list[str]]:
    """Load and deduplicate spam and ham messages from UCI SMSSpamCollection."""
    if not path.exists():
        raise FileNotFoundError(f"UCI SMS file not found: {path}")

    spam_seen: set[str] = set()
    ham_seen: set[str] = set()
    spam_texts: list[str] = []
    ham_texts: list[str] = []

    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            parts = line.rstrip("\r\n").split("\t", maxsplit=1)
            if len(parts) != 2:
                continue
            raw_label, raw_text = parts[0].strip().lower(), parts[1]
            cleaned = scrub_pii(raw_text)
            if len(cleaned) < 15:
                continue
            if raw_label == "spam" and cleaned not in spam_seen:
                spam_seen.add(cleaned)
                spam_texts.append(cleaned)
            elif raw_label == "ham" and cleaned not in ham_seen:
                ham_seen.add(cleaned)
                ham_texts.append(cleaned)

    return spam_texts, ham_texts


def load_telegram_native(path: Path) -> list[dict[str, str]]:
    """Load curated Telegram-native rows and enforce exact class balance."""
    if not path.exists():
        raise FileNotFoundError(f"Curated Telegram JSON not found: {path}")

    with path.open("r", encoding="utf-8") as handle:
        raw_items: object = json.load(handle)

    if not isinstance(raw_items, list):
        raise ValueError("Curated Telegram JSON must be a list of objects.")

    scam_rows: list[dict[str, str]] = []
    not_scam_rows: list[dict[str, str]] = []
    seen_texts: set[str] = set()

    for item in raw_items:
        if not isinstance(item, dict):
            raise ValueError("Each Telegram entry must be a JSON object.")
        label = item.get("label")
        raw_text = item.get("text")
        if label not in {"Scam", "Not Scam"} or not isinstance(raw_text, str):
            raise ValueError(f"Invalid Telegram entry: {item}")
        cleaned = scrub_pii(raw_text)
        if cleaned in seen_texts:
            continue
        seen_texts.add(cleaned)
        row = {
            "text": cleaned,
            "label": label,
            "source_slice": "Telegram-Native",
        }
        if label == "Scam":
            scam_rows.append(row)
        else:
            not_scam_rows.append(row)

    if len(scam_rows) < TELEGRAM_PER_CLASS or len(not_scam_rows) < TELEGRAM_PER_CLASS:
        raise ValueError(
            f"Expected at least {TELEGRAM_PER_CLASS} rows per class in Telegram-Native; "
            f"found Scam={len(scam_rows)}, Not Scam={len(not_scam_rows)}."
        )

    return scam_rows[:TELEGRAM_PER_CLASS] + not_scam_rows[:TELEGRAM_PER_CLASS]


def build_dataset() -> list[dict[str, str | int]]:
    """Sample, merge, shuffle (seed=42), and write Dataset/dataset.csv."""
    rng = random.Random(RANDOM_SEED)

    spam_texts, ham_texts = load_uci_sms(UCI_SMS_PATH)
    if len(spam_texts) < SMS_PER_CLASS or len(ham_texts) < SMS_PER_CLASS:
        raise ValueError(
            f"Insufficient UCI SMS rows: spam={len(spam_texts)}, ham={len(ham_texts)}"
        )

    sampled_spam = rng.sample(spam_texts, SMS_PER_CLASS)
    sampled_ham = rng.sample(ham_texts, SMS_PER_CLASS)

    sms_rows: list[dict[str, str]] = [
        {"text": text, "label": "Scam", "source_slice": "SMS-Adapted"}
        for text in sampled_spam
    ] + [
        {"text": text, "label": "Not Scam", "source_slice": "SMS-Adapted"}
        for text in sampled_ham
    ]

    telegram_rows = load_telegram_native(TELEGRAM_CURATED_PATH)

    combined = sms_rows + telegram_rows
    rng.shuffle(combined)

    final_rows: list[dict[str, str | int]] = [
        {
            "id": idx,
            "text": row["text"],
            "label": row["label"],
            "source_slice": row["source_slice"],
        }
        for idx, row in enumerate(combined, start=1)
    ]

    OUTPUT_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_CSV_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["id", "text", "label", "source_slice"],
        )
        writer.writeheader()
        writer.writerows(final_rows)

    return final_rows


def validate_dataset(path: Path) -> dict[str, int]:
    """Validate output CSV schema, balance, duplicates, and zero-PII checks."""
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        expected_fields = ["id", "text", "label", "source_slice"]
        if reader.fieldnames != expected_fields:
            raise AssertionError(f"Unexpected columns: {reader.fieldnames}")
        rows = list(reader)

    texts = [r["text"] for r in rows]
    if len(texts) != len(set(texts)):
        raise AssertionError("Duplicate messages found in dataset.csv.")

    for row in rows:
        if not row["text"].strip():
            raise AssertionError(f"Empty text at id={row['id']}")
        if row["label"] not in {"Scam", "Not Scam"}:
            raise AssertionError(f"Invalid label at id={row['id']}: {row['label']}")
        if row["source_slice"] not in {"SMS-Adapted", "Telegram-Native"}:
            raise AssertionError(
                f"Invalid source_slice at id={row['id']}: {row['source_slice']}"
            )
        if EMAIL_RE.search(row["text"]) or PHONE_RE.search(row["text"]):
            raise AssertionError(f"Potential PII detected at id={row['id']}")

    counts = {
        "total": len(rows),
        "scam": sum(1 for r in rows if r["label"] == "Scam"),
        "not_scam": sum(1 for r in rows if r["label"] == "Not Scam"),
        "sms_scam": sum(
            1
            for r in rows
            if r["source_slice"] == "SMS-Adapted" and r["label"] == "Scam"
        ),
        "sms_not_scam": sum(
            1
            for r in rows
            if r["source_slice"] == "SMS-Adapted" and r["label"] == "Not Scam"
        ),
        "tg_scam": sum(
            1
            for r in rows
            if r["source_slice"] == "Telegram-Native" and r["label"] == "Scam"
        ),
        "tg_not_scam": sum(
            1
            for r in rows
            if r["source_slice"] == "Telegram-Native" and r["label"] == "Not Scam"
        ),
    }
    return counts


if __name__ == "__main__":
    build_dataset()
    summary = validate_dataset(OUTPUT_CSV_PATH)
    print(json.dumps(summary, indent=2))
