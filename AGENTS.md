# AGENTS.md — Telegram Scam Detection (IQB20104)

## Project Overview
This repository contains the **Telegram Scam Detection (AIE)** project (`iqb20104-telegram-scam-detection`). It uses local LLMs via Ollama (`llama3` / `qwen2.5`) and a desktop GUI built with PySide6 to detect and analyze Telegram scam messages.

## Repository Structure
- `Source_Code/` — Application source code (backend inference, JSON validation, PySide6 GUI, evaluation scripts).
- `Dataset/` — Raw and processed datasets used for testing and evaluation.
- `Supporting_Materials/` — Documentation, reports, diagrams, and reference materials.
- `.agents/rules/` — Persistent project coding and integrity rules (see `.agents/rules/coding.md`).
- `.agents/skills/` — Project-specific agent skills (e.g., `.agents/skills/humanizer/`).
- `PROJECT_STATE.md` — Living tracker of milestones, current progress, and next steps.

## Key Constraints
- Follow all rules in `.agents/rules/coding.md`.
- Always check and update `PROJECT_STATE.md` when completing milestones or changing architecture.
- Target runtime: **Python 3.12** inside a local `.venv/`.
