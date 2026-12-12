---
trigger: always_on
---

# Project Coding & Integrity Rules

## Runtime & Environment
- **Python Version:** Use **Python 3.12** (currently `3.12.0`). Keep syntax and dependencies compatible with Python 3.12.
- Use a project-local virtual environment (`.venv/`) for all dependencies; never commit `.venv/`.

## Desktop GUI
- **PySide6 Only:** All desktop GUI components MUST be built using **PySide6**.
- Do NOT introduce alternative GUI frameworks (no Tkinter, PyQt5, PyQt6, wxPython, Kivy, or web-based wrappers for the desktop app).

## LLM Integration
- **Ollama Backend:** Use **Ollama** with **`llama3`** or **`qwen2.5`** models for scam detection and analysis.
- Keep model selection configurable between `llama3` and `qwen2.5`.

## Strict JSON Validation
- All structured LLM outputs and external payloads MUST undergo **strict JSON validation** (e.g., via `pydantic` or explicit schema validation with strict types, required fields, and allowed enum/range checks).
- Never blindly trust raw LLM text or use loose `json.loads` without validating required keys and value types.
- Handle malformed JSON or schema violations explicitly (log/report the validation error or retry cleanly; never silently coerce invalid data into fake results).

## Scientific & Reporting Integrity
- **Never Fabricate Metrics:** Never invent, estimate, or hardcode evaluation metrics (accuracy, precision, recall, F1, latency, confusion matrices, dataset counts, etc.).
- Every metric reported in code comments, UI, logs, or documentation MUST be directly computed from actual executed experiments on real data. If an experiment has not been run yet, explicitly state that results are pending.
