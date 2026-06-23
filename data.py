"""Workflow Orchestration Directory — curated registry.

A catalog of **data & ML workflow orchestrators** — the schedulers/engines that
run DAGs and pipelines (general orchestrators, ML/data pipeline frameworks, and
newer entrants).

This is distinct from AI app/agent builders and from agent frameworks: these run
*workflows*. Each entry records: name, org, category, whether it is open source,
its license, a short note, and a GitHub link. Uncertain licenses/URLs are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    general_orchestrator = "general_orchestrator"
    ml_pipeline = "ml_pipeline"
    modern = "modern"

    @property
    def label(self) -> str:
        return {
            "general_orchestrator": "General Orchestrators",
            "ml_pipeline": "ML / Data Pipelines",
            "modern": "Modern / Newer",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo
    open_source: bool
    license: str           # SPDX-ish id, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public workflow orchestrators (links only).
# Licenses verified to best effort; uncertain ones omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- General orchestrators ---
    Tool("Apache Airflow", "Apache", Category.general_orchestrator,
         "https://github.com/apache/airflow", True, "Apache-2.0",
         note="The de-facto Python DAG scheduler for data pipelines.",
         tags=("dag", "scheduler", "popular")),
    Tool("Prefect", "Prefect", Category.general_orchestrator,
         "https://github.com/PrefectHQ/prefect", True, "Apache-2.0",
         note="Pythonic, dynamic workflow orchestration with observability.",
         tags=("python", "dynamic")),
    Tool("Dagster", "Dagster", Category.general_orchestrator,
         "https://github.com/dagster-io/dagster", True, "Apache-2.0",
         note="Asset-oriented orchestrator for data & ML.",
         tags=("assets", "data")),
    Tool("Luigi", "Spotify", Category.general_orchestrator,
         "https://github.com/spotify/luigi", True, "Apache-2.0",
         note="Spotify's classic dependency-graph batch pipeline tool.",
         tags=("batch", "classic")),
    Tool("Argo Workflows", "Argo Project", Category.general_orchestrator,
         "https://github.com/argoproj/argo-workflows", True, "Apache-2.0",
         note="Kubernetes-native container workflow engine.",
         tags=("kubernetes", "containers")),

    # --- ML / data pipelines ---
    Tool("Flyte", "Flyte", Category.ml_pipeline,
         "https://github.com/flyteorg/flyte", True, "Apache-2.0",
         note="Kubernetes-native, strongly-typed ML/data workflows.",
         tags=("kubernetes", "typed")),
    Tool("Metaflow", "Netflix", Category.ml_pipeline,
         "https://github.com/Netflix/metaflow", True, "Apache-2.0",
         note="Human-friendly framework for ML/data science projects.",
         tags=("ml", "human-friendly")),
    Tool("Kedro", "Kedro", Category.ml_pipeline,
         "https://github.com/kedro-org/kedro", True, "Apache-2.0",
         note="Reproducible, modular data-science pipelines.",
         tags=("reproducible", "modular")),
    Tool("ZenML", "ZenML", Category.ml_pipeline,
         "https://github.com/zenml-io/zenml", True, "Apache-2.0",
         note="MLOps framework for portable, production ML pipelines.",
         tags=("mlops", "portable")),

    # --- Modern / newer ---
    Tool("Kestra", "Kestra", Category.modern,
         "https://github.com/kestra-io/kestra", True, "Apache-2.0",
         note="Declarative, YAML-based, event-driven orchestration.",
         tags=("yaml", "declarative")),
    Tool("Mage", "Mage", Category.modern,
         "https://github.com/mage-ai/mage-ai", True, "Apache-2.0",
         note="Modern, hybrid notebook-style pipeline tool.",
         tags=("notebook", "modern")),
    Tool("Temporal", "Temporal", Category.modern,
         "https://github.com/temporalio/temporal", True, "MIT",
         note="Durable execution engine for long-running workflows.",
         tags=("durable", "execution")),
    Tool("Windmill", "Windmill Labs", Category.modern,
         "https://github.com/windmill-labs/windmill", True, "AGPL-3.0",
         note="Turn scripts into workflows and internal UIs (developer platform).",
         tags=("scripts", "platform")),
]
