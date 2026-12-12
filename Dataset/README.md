# Dataset Documentation — IQB20104 Group 4

## Overview
`Dataset/dataset.csv` contains **260 balanced messages** (50% `Scam`, 50% `Not Scam`) built reproducibly via `Source_Code/build_dataset.py` with `RANDOM_SEED = 42`.

## Schema
| Column | Values | Description |
| :--- | :--- | :--- |
| `id` | `1`–`260` | Sequential message identifier |
| `text` | string | Cleaned, PII-scrubbed message text |
| `label` | `Scam`, `Not Scam` | Ground-truth binary class |
| `source_slice` | `SMS-Adapted`, `Telegram-Native` | Evaluation subset tag for slice-based analysis |

## Verified Slice Breakdown
| Source Slice | Scam | Not Scam | Total |
| :--- | ---: | ---: | ---: |
| `SMS-Adapted` | 90 | 90 | 180 |
| `Telegram-Native` | 40 | 40 | 80 |
| **Total** | **130** | **130** | **260** |

## Provenance & Ethics
1. **`SMS-Adapted` (180 rows):** Randomly sampled (`seed=42`) from the public **UCI SMS Spam Collection** (Almeida et al., 2011; https://archive.ics.uci.edu/ml/datasets/SMS+Spam+Collection).
2. **`Telegram-Native` (80 rows):** 40 scam messages grounded in public cybersecurity awareness advisories (Bitdefender, Kaspersky, FTC, Surfshark, Coinbase — crypto giveaways, fake task/job scams, admin/support impersonation, phishing bots, fake Telegram Premium, investment/pump-and-dump lures, romance/pig-butchering) + 40 benign everyday Telegram group/DM messages (`Dataset/raw/telegram_native_curated.json`).
3. **Zero PII:** Phone numbers and email addresses are automatically redacted to `[REDACTED_PHONE]` and `[REDACTED_EMAIL]`; URLs in curated examples use defanged `.example` placeholders. No private Telegram messages were collected.
