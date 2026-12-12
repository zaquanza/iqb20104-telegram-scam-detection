---
trigger: always_on
---

# Coding & Integrity Rules

## Python Standards
1. **Python 3.11+:** Keep all syntax and dependencies compatible with Python 3.11+ (workspace uses Python 3.12).
2. **PEP 8:** Follow PEP 8 formatting and naming conventions across all Python files.
3. **Type Hints:** Annotate function signatures, return types, and structured data with Python type hints.

## Architecture & Libraries
1. **PySide6 Only for GUI:** Build all desktop UI components exclusively with PySide6 (no Tkinter, PyQt5/PyQt6, wxPython, Kivy, or web wrappers).
2. **Ollama Backend:** Use local Ollama with `llama3` and `qwen2.5` for inference.
3. **Evaluation Stack:** Use `scikit-learn` and `seaborn` for metrics and plots.

## Validation & Reproducibility
1. **Strict `json.loads()` Validation:** Parse every Ollama structured output with `json.loads()` and strictly validate required keys, value types, and allowed ranges/enums. Handle malformed JSON explicitly; never silently coerce invalid outputs.
2. **Fixed Random Seeds:** Set explicit, fixed random seeds (e.g., `random`, `numpy`, `scikit-learn` `random_state`) for all sampling, splits, and experiments.

## Reporting Integrity
1. **Never Fabricate Metrics:** Never invent, estimate, or hardcode accuracy, precision, recall, F1, confusion matrices, or dataset statistics. Report only values computed from actual executed runs.
