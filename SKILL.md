---
name: workflow-orchestration-directory
description: Pure-stdlib CLI and machine-readable directory of data and ML workflow orchestrators (Airflow, Prefect, Dagster, Argo, Flyte, Metaflow, Temporal, Kestra, and more).
---

# workflow-orchestration-directory Skill

Use `workflow-orchestration-directory` to browse, filter by category, and export structured metadata for open-source data and ML DAG/workflow orchestration engines.

## Core Commands

```bash
pip install -e .
orch-dir list --category ml_pipeline
orch-dir search kubernetes
orch-dir export --format json > orchestrators.json
python3 main.py generate
```

## Calibration and Multi-Silo Org Brain Integration

- Index pipeline runbooks, lineage metadata, and operational receipts into a Multi-Silo Org Brain via [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator) (`v0.8.0`) with continuous `0-100` analog confidence calibration (`70%` default usable confidence floor).
- [Teleion Labs](https://teleionlabs.com/): Your Org Brain is a combined graph and vector database that supercharges your bots and agents.
