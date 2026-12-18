"""
Export the causal structure learning benchmark's run databases into the JSON files the
site's charts read.

Each learner is read from the database of the pull request that added it, so every
learner's runs are the ones its pull request reports. Run:

    python tools/export_results.py

Each learner names the folder of its run database; the folders are looked up in the
directories listed in the BENCHMARK_RESULTS environment variable (separated like PATH):

    BENCHMARK_RESULTS=/data/runs:/data/more_runs python tools/export_results.py
"""

from __future__ import annotations

import json
import os
import sqlite3
import statistics
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "docs" / "assets" / "data"
SEARCHED = [Path(entry) for entry in os.environ.get("BENCHMARK_RESULTS", "").split(os.pathsep) if entry]


def located(name: str) -> Path:
    for directory in SEARCHED:
        if (directory / name / "results.sqlite").exists():
            return directory / name
    raise FileNotFoundError(f"No run database {name}/results.sqlite in BENCHMARK_RESULTS={SEARCHED}")


@dataclass(frozen=True)
class Learner:
    key: str
    label: str
    family: str
    pull_request: int
    database: str
    columns: str
    hidden_causes: bool


SOURCES = [
    Learner("PETER_CLARK_G_SQUARED", "PC (G²)", "constraint", 1128, "sldb", "levels", False),
    Learner("GREEDY_EQUIVALENCE_SEARCH_BAYESIAN_DIRICHLET", "GES (BDeu)", "score", 1156, "sldb_grasp", "levels", False),
    Learner("GREEDY_RELAXATIONS_BAYESIAN_DIRICHLET", "GRaSP (BDeu)", "order", 1156, "sldb_grasp", "levels", False),
    Learner("BEST_ORDER_SCORE_SEARCH_BAYESIAN_DIRICHLET", "BOSS (BDeu)", "order", 1172, "sldb_boss", "levels", False),
    Learner("FAST_CAUSAL_INFERENCE_G_SQUARED", "FCI (G²)", "hidden", 1138, "sldb_fci", "levels", True),
    Learner("TETRAD_FAST_CAUSAL_INFERENCE", "Tetrad FCI", "baseline", 1138, "sldb_fci", "levels", True),
    Learner("TETRAD_REALLY_FAST_CAUSAL_INFERENCE", "Tetrad RFCI", "baseline", 1138, "sldb_fci", "levels", True),
    Learner("TETRAD_GREEDY_FAST_CAUSAL_INFERENCE", "Tetrad GFCI", "baseline", 1138, "sldb_fci", "levels", True),
    Learner("TETRAD_GREEDY_RELAXATIONS_FAST_CAUSAL_INFERENCE", "Tetrad GRaSP-FCI", "baseline", 1138, "sldb_fci", "levels", True),
    Learner("PCALG_FAST_CAUSAL_INFERENCE", "pcalg FCI", "baseline", 1138, "sldb_fci", "levels", True),
    Learner("PCALG_REALLY_FAST_CAUSAL_INFERENCE", "pcalg RFCI", "baseline", 1138, "sldb_fci", "levels", True),
    Learner("PETER_CLARK_FISHER_Z", "PC (Fisher z)", "constraint", 1180, "sldb_cont", "numbers", False),
    Learner("PETER_CLARK_KERNEL", "PC (KCI)", "constraint", 1180, "sldb_cont", "numbers", False),
    Learner("PETER_CLARK_RANDOMIZED_KERNEL", "PC (RCIT)", "constraint", 1180, "sldb_cont", "numbers", False),
    Learner("FAST_CAUSAL_INFERENCE_FISHER_Z", "FCI (Fisher z)", "hidden", 1180, "sldb_cont", "numbers", True),
    Learner("FAST_CAUSAL_INFERENCE_RANDOMIZED_KERNEL", "FCI (RCIT)", "hidden", 1180, "sldb_cont", "numbers", True),
    Learner("GREEDY_EQUIVALENCE_SEARCH_INFORMATION_CRITERION", "GES (BIC)", "score", 1180, "sldb_cont", "numbers", False),
    Learner("GREEDY_EQUIVALENCE_SEARCH_GENERALIZED_SCORE", "GES (generalized score)", "score", 1251, "sldb_ext_generalized_v2", "numbers", False),
    Learner("GREEDY_RELAXATIONS_INFORMATION_CRITERION", "GRaSP (BIC)", "order", 1180, "sldb_cont", "numbers", False),
    Learner("BEST_ORDER_SCORE_SEARCH_INFORMATION_CRITERION", "BOSS (BIC)", "order", 1180, "sldb_cont", "numbers", False),
    Learner("EXACT_SEARCH_INFORMATION_CRITERION", "Exact search (BIC)", "exact", 1189, "sldb_exact", "numbers", False),
    Learner("DIRECT_LINEAR_NON_GAUSSIAN", "DirectLiNGAM", "functional", 1213, "sldb_lingam_v2", "numbers", False),
    Learner("REPETITIVE_CAUSAL_DISCOVERY", "RCD", "functional", 1232, "sldb_rcd_v2", "numbers", True),
    Learner("REPETITIVE_CAUSAL_DISCOVERY_WITHOUT_NORMALITY_TEST", "RCD (no normality test)", "functional", 1232, "sldb_rcd_no_normality", "numbers", True),
    Learner("CAUSAL_ADDITIVE_MODEL_WITH_UNOBSERVED_VARIABLES", "CAM-UV", "functional", 1244, "sldb_ext_camuv", "numbers", True),
]

REGIMES = Learner("CHANGING_DISTRIBUTION_G_SQUARED", "CD-NOD", "regimes", 1201, "sldb_cdnod_v2", "levels", False)
MECHANISM_SHIFT = Learner("SPARSE_MECHANISM_SHIFT_G_SQUARED", "Sparse mechanism shift", "regimes", 1265, "sldb_ext_mechanism_v2", "levels", False)

DETERMINISTIC = [
    Learner("DETERMINISM_AWARE_GREEDY_EQUIVALENCE_SEARCH", "DGES", "score", 1261, "sldb_ext_deterministic", "numbers", False),
    Learner("GREEDY_EQUIVALENCE_SEARCH_INFORMATION_CRITERION", "GES (BIC)", "score", 1261, "sldb_ext_deterministic", "numbers", False),
    Learner("PETER_CLARK_FISHER_Z", "PC (Fisher z)", "constraint", 1261, "sldb_ext_deterministic", "numbers", False),
]

MECHANISMS = {
    "NOISY_OR": "noisy-or",
    "CATEGORICAL": "categorical",
    "LINEAR_GAUSSIAN": "linear Gaussian",
    "LINEAR_NON_GAUSSIAN": "linear non-Gaussian",
    "NONLINEAR_ADDITIVE": "nonlinear additive",
}

QUERY = """
select r.learner, r.knowledge, r.mechanism, r.network, r.node_count, r.hidden_count,
 {deterministic} as deterministic_count, r.sample_count, r.status, r.refusal, r.learning_seconds, r.assumptions_hold,
 g.adjacency_precision, g.adjacency_recall, g.arrowhead_precision, g.arrowhead_recall,
 g.structural_hamming_distance,
 i.pair_count, i.identified_valid, i.identified_invalid, i.partial_covers_valid,
 i.partial_all_invalid, i.refused_where_valid_set_exists, i.refused_correctly,
 e.question_count, e.learned_question_count, e.learned_error, e.oracle_error, e.unadjusted_error
from StructureRunDAO r
left join GraphScoresDAO g on g.database_id = r._graph_scores_id
left join IdentificationSharesDAO i on i.database_id = r._identification_id
left join InterventionalErrorsDAO e on e.database_id = r._interventional_id
"""


def short(value):
    return None if value is None else str(value).rsplit(".", 1)[-1]


def f1(precision, recall):
    if precision is None or recall is None:
        return None
    return 0.0 if precision + recall == 0 else 2 * precision * recall / (precision + recall)


def runs_of(learner: Learner) -> list[dict]:
    connection = sqlite3.connect(f"file:{located(learner.database) / 'results.sqlite'}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    columns = {row["name"] for row in connection.execute("pragma table_info(StructureRunDAO)")}
    deterministic = "r.deterministic_count" if "deterministic_count" in columns else "0"
    runs = []
    for row in connection.execute(QUERY.format(deterministic=deterministic)):
        if short(row["learner"]) != learner.key:
            continue
        identified = bool(row["pair_count"])
        runs.append(
            {
                "learner": learner.label,
                "tiers": short(row["knowledge"]) != "NONE",
                "mechanism": MECHANISMS.get(short(row["mechanism"]), short(row["mechanism"])),
                "network": None if row["network"] is None else short(row["network"]).lower(),
                "nodes": row["node_count"],
                "hidden": row["hidden_count"],
                "deterministic": row["deterministic_count"],
                "rows": row["sample_count"],
                "status": short(row["status"]),
                "seconds": row["learning_seconds"],
                "assumptions_hold": bool(row["assumptions_hold"]),
                "adjacency_f1": f1(row["adjacency_precision"], row["adjacency_recall"]),
                "arrowhead_f1": f1(row["arrowhead_precision"], row["arrowhead_recall"]),
                "shd": row["structural_hamming_distance"],
                "valid": row["identified_valid"] if identified else None,
                "invalid": row["identified_invalid"] if identified else None,
                "partial": (
                    (row["partial_covers_valid"] or 0) + (row["partial_all_invalid"] or 0)
                    if identified
                    else None
                ),
                "refused": (
                    (row["refused_where_valid_set_exists"] or 0) + (row["refused_correctly"] or 0)
                    if identified
                    else None
                ),
                "learned_error": row["learned_error"],
                "oracle_error": row["oracle_error"],
                "unadjusted_error": row["unadjusted_error"],
            }
        )
    return runs


def mean(values):
    values = [value for value in values if value is not None]
    return round(statistics.fmean(values), 4) if values else None


def median(values):
    values = [value for value in values if value is not None]
    return round(statistics.median(values), 4) if values else None


def summary(runs: list[dict]) -> dict:
    finished = [run for run in runs if run["status"] == "FINISHED"]
    return {
        "runs": len(runs),
        "finished": len(finished),
        "refused": sum(run["status"] == "REFUSED" for run in runs),
        "timed_out": sum(run["status"] == "TIMED_OUT" for run in runs),
        "failed": sum(run["status"] == "FAILED" for run in runs),
        "assumptions_hold": bool(runs) and all(run["assumptions_hold"] for run in runs),
        "adjacency_f1": mean(run["adjacency_f1"] for run in finished),
        "arrowhead_f1": mean(run["arrowhead_f1"] for run in finished),
        "shd": mean(run["shd"] for run in finished),
        "valid": mean(run["valid"] for run in finished),
        "invalid": mean(run["invalid"] for run in finished),
        "partial": mean(run["partial"] for run in finished),
        "refused_answer": mean(run["refused"] for run in finished),
        "learned_error": mean(run["learned_error"] for run in finished),
        "oracle_error": mean(run["oracle_error"] for run in finished),
        "unadjusted_error": mean(run["unadjusted_error"] for run in finished),
        "seconds": median(run["seconds"] for run in finished),
    }


def grouped(runs: list[dict], *fields: str) -> list[dict]:
    groups = defaultdict(list)
    for run in runs:
        groups[tuple(run[field] for field in fields)].append(run)
    return [dict(zip(fields, key)) | summary(members) for key, members in sorted(groups.items(), key=str)]


def hidden_group(run: dict) -> str:
    return "none hidden" if run["hidden"] == 0 else "1–2 hidden"


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    runs = [run for learner in SOURCES for run in runs_of(learner)]
    for run in runs:
        run["hidden_group"] = hidden_group(run)
    random = [run for run in runs if run["network"] is None]
    networks = [run for run in runs if run["network"] is not None]
    regimes = runs_of(REGIMES) + runs_of(MECHANISM_SHIFT)
    deterministic = [run for learner in DETERMINISTIC for run in runs_of(learner)]

    learners = [
        {
            "label": learner.label,
            "family": learner.family,
            "pull_request": learner.pull_request,
            "columns": learner.columns,
            "hidden_causes": learner.hidden_causes,
        }
        for learner in SOURCES + [REGIMES, MECHANISM_SHIFT, DETERMINISTIC[0]]
    ]
    counted = runs + regimes + deterministic
    totals = {
        "runs": len(counted),
        "finished": sum(run["status"] == "FINISHED" for run in counted),
        "refused": sum(run["status"] == "REFUSED" for run in counted),
        "timed_out": sum(run["status"] == "TIMED_OUT" for run in counted),
        "failed": sum(run["status"] == "FAILED" for run in counted),
        "learners": len(learners),
        "datasets_random": len({(r["mechanism"], r["nodes"], r["hidden"], r["rows"]) for r in random}),
    }
    data = {
        "totals": totals,
        "learners": learners,
        "conditions": grouped(
            [run for run in random if not run["tiers"]], "learner", "mechanism", "hidden_group"
        ),
        "curves": grouped(
            [run for run in random if not run["tiers"] and run["hidden"] == 0],
            "learner",
            "mechanism",
            "rows",
        ),
        "tiers": grouped([run for run in random if run["hidden"] == 0], "learner", "mechanism", "tiers"),
        "networks": grouped(networks, "learner", "network", "tiers", "rows"),
        "networks_overall": grouped(networks, "learner", "network"),
        "speed": grouped([run for run in random if not run["tiers"]], "learner", "nodes"),
    }
    regime_baseline = Learner("PETER_CLARK_G_SQUARED", "PC (G², pooled)", "constraint", 1201, REGIMES.database, "levels", False)
    data["regimes"] = grouped(regimes + runs_of(regime_baseline), "learner", "mechanism", "tiers")
    data["deterministic"] = grouped(
        [run for run in deterministic if not run["tiers"]], "learner", "mechanism", "deterministic"
    )
    (OUTPUT / "benchmark.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    print(json.dumps(totals, indent=1))


if __name__ == "__main__":
    main()
