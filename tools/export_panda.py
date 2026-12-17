"""
Export the Panda tower demo's recorded runs (written by the demo for the cramera viewer)
into docs/assets/data/panda.json, for the diagnosis chart on the robots page.

    PANDA_EXPERIMENT=~/.cramera/experiments/panda_cube_stacking python tools/export_panda.py
"""

from __future__ import annotations

import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = Path(os.environ.get("PANDA_EXPERIMENT", Path.home() / ".cramera" / "experiments" / "panda_cube_stacking"))


def main() -> None:
    index = json.loads((EXPERIMENT / "runs" / "index.json").read_text())
    graph = json.loads((EXPERIMENT / "causal_graph.json").read_text())
    runs, diagnoses = [], []
    for entry in index["runs"]:
        record = json.loads((EXPERIMENT / "runs" / entry["run"] / "neem.json").read_text())
        runs.append(
            {
                "run": entry["run"],
                "title": entry["title"],
                "cube": entry["cube"],
                "succeeded": entry["succeeded"],
                "outcome": record["outcome"]["summary"],
                "primary_cause": entry["primaryCause"],
                "parameters": record["parameters"],
            }
        )
        for item in record.get("diagnosis") or []:
            diagnoses.append(
                {
                    "attempt": entry["title"].replace("Tower 1 · ", ""),
                    "action": item["action"],
                    "parameter": item["parameter"].replace("_", " "),
                    "failed_value": round(item["failedValue"], 4),
                    "failed_support": round(item["failedSupport"], 5),
                    "corrected_value": round(item["correctedValue"], 4),
                    "corrected_support": round(item["correctedSupport"], 5),
                    "verdict": item["verdict"].replace("_", " "),
                }
            )
    data = {
        "note": graph["note"],
        "graph": {"nodes": graph["nodes"], "edges": graph["edges"], "notes": graph["notes"]},
        "runs": runs,
        "diagnoses": diagnoses,
    }
    (ROOT / "docs" / "assets" / "data" / "panda.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    print(len(runs), "runs,", len(diagnoses), "diagnosis rows")


if __name__ == "__main__":
    main()
