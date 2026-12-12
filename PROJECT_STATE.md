# PROJECT_STATE.md — IQB20104 Group 4

## Current Phase
- **Sprint:** Sprint 1 (Data & Papers — Now to Dec 16)
- **Status:** Dataset built and validated (`Dataset/dataset.csv` = 260 balanced rows)

## Completed
1. Initialized repo, rules (`.agents/rules/coding.md`), and local Ollama models (`llama3`, `qwen2.5`).
2. Downloaded UCI SMS Spam Collection and curated `Dataset/raw/telegram_native_curated.json`.
3. Built and validated `Dataset/dataset.csv` via `Source_Code/build_dataset.py` (`seed=42`): 260 rows (`180 SMS-Adapted` + `80 Telegram-Native`, exact 50/50 split, zero PII, zero duplicates).
4. Documented provenance and ethics in `Dataset/README.md`.

## Next Action
1. Write summaries for Core Papers 1 & 2 (Topcuoglu et al., 2026; SCRIPTMIND — Kim et al., 2026) in `Supporting_Materials/` (Zaq) while Maududy covers Core Paper 3 + Workflow Diagram.

## Remaining Sprint 1 Checklist
1. Summarize Core Papers 1 & 2 in `Supporting_Materials/`.
2. Coordinate Core Paper 3 + 2 supporting papers + Workflow Diagram with Maududy.
3. Commit Sprint 1 dataset and script to `main` (and push once Git SSL backend is switched to `openssl`).
