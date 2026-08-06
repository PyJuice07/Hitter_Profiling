from __future__ import annotations
import pandas as pd

REFERENCE = {
    "bat_speed": {"target": 70.0, "weight": 0.18, "label": "Bat speed"},
    "exit_velocity": {"target": 92.0, "weight": 0.16, "label": "Exit velocity"},
    "smash_factor": {"target": 1.23, "weight": 0.15, "label": "Smash factor"},
    "zone_contact": {"target": 0.84, "weight": 0.17, "label": "Zone contact"},
    "chase_rate": {"target": 0.27, "weight": 0.17, "label": "Chase control"},
    "swing_decision_score": {"target": 0.72, "weight": 0.17, "label": "Swing decisions"},
}


def normalized_score(metric: str, value: float) -> float:
    target = REFERENCE[metric]["target"]
    if metric == "chase_rate":
        return max(0.0, min(1.0, target / max(value, 0.01)))
    return max(0.0, min(1.0, value / target))


def assess_hitter(player: dict) -> dict:
    scores = {
        metric: normalized_score(metric, float(player[metric]))
        for metric in REFERENCE
    }

    power = (
        0.50 * scores["bat_speed"]
        + 0.30 * scores["exit_velocity"]
        + 0.20 * scores["smash_factor"]
    )
    contact = (
        0.60 * scores["zone_contact"]
        + 0.40 * scores["smash_factor"]
    )
    decisions = (
        0.55 * scores["swing_decision_score"]
        + 0.45 * scores["chase_rate"]
    )
    overall = 0.36 * power + 0.32 * contact + 0.32 * decisions

    domains = {
        "Power": power,
        "Bat-to-ball": contact,
        "Swing decisions": decisions,
    }
    limiting = min(domains, key=domains.get)

    return {
        "metric_scores": scores,
        "domain_scores": domains,
        "overall_score": overall,
        "limiting_factor": limiting,
    }


def percentile_profile(history: pd.DataFrame, player: dict) -> pd.DataFrame:
    metrics = [
        "bat_speed", "exit_velocity", "smash_factor",
        "zone_contact", "swing_decision_score"
    ]
    rows = []
    for metric in metrics:
        value = float(player[metric])
        percentile = float((history[metric] <= value).mean())
        rows.append({
            "Metric": REFERENCE[metric]["label"],
            "Value": value,
            "Historical percentile": percentile,
        })

    chase_value = float(player["chase_rate"])
    chase_pct = float((history["chase_rate"] >= chase_value).mean())
    rows.append({
        "Metric": "Chase control",
        "Value": chase_value,
        "Historical percentile": chase_pct,
    })
    return pd.DataFrame(rows)
