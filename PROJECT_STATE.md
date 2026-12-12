# Project State — Telegram Scam Detection (IQB20104)

## Current Phase
- **Phase:** Initialization & Scaffolding
- **Status:** In Progress

## Completed
- [x] Initialized Git repository on `main` and linked remote `origin` (`https://github.com/zaquanza/iqb20104-telegram-scam-detection.git`).
- [x] Scaffolded project directory structure (`Source_Code/`, `Dataset/`, `Supporting_Materials/`, `.agents/rules/`, `.agents/skills/humanizer/`).
- [x] Added `.gitignore`, `AGENTS.md`, `PROJECT_STATE.md`, and `.agents/rules/coding.md`.

## Next Milestones
- [ ] Set up Python 3.12 virtual environment (`.venv/`) and dependencies (`PySide6`, `ollama` / `requests`, `pydantic`).
- [ ] Add/prepare Telegram scam dataset in `Dataset/`.
- [ ] Implement Ollama (`llama3` / `qwen2.5`) scam detection pipeline with strict JSON schema validation.
- [ ] Build PySide6 desktop GUI in `Source_Code/`.
- [ ] Run real evaluation experiments and record verified metrics.

## Notes & Decisions
- GUI framework locked to **PySide6**.
- Local LLM inference via **Ollama** (`llama3` / `qwen2.5`).
- All reported metrics must come from actual recorded runs (never fabricated).
