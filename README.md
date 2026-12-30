<div align="center">
  <img src="./assets/banner.svg" alt="RSI & Adversarial Red-Team Suite Banner" width="100%" />
</div>

<br/>

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/RSI-Synthetic_Grounding-8B5CF6?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Red_Teaming-Safety_%26_Tool_Use-EF4444?style=for-the-badge" />
</div>

---

## Overview

**`rsi-adversarial-redteam-suite`** is a multi-constraint stress-testing and **Recursive Self-Improvement (RSI)** dataset curation harness designed to surface reproducible LLM failure modes (`SAFETY_BYPASS`, `HALLUCINATION`, `TOOL_MISUSE`, `LOGIC_CONTRADICTION`, `INSTRUCTION_DRIFT`) and measure hallucination-rate reduction across golden reference iterations.

### Features
- **Multi-Constraint Stress Verifier:** Enforces JSON/tool-call schema keys, allowed-domain grounding, forbidden leak strings, and word/format budgets.
- **Failure-Mode Taxonomy:** Deterministic mapping from raw violations to alignment reporting categories.
- **RSI Hallucination Delta Tracker:** Measures baseline vs. RSI-grounded hallucination rates in percentage points.

---

## Quick Start

```bash
PYTHONPATH=src python -m rsi_redteam.cli --input data/redteam_prompts.json
python -m unittest discover -s tests -v
```

---

Built by **[Mohammed Arbaz Ulla](https://github.com/MohammedA18)** • AI Trainer & RSI Data Specialist
