import pandas as pd
from src.assessment import assess_hitter
from src.programming import build_development_plan, build_session_plan


def sample_player():
    return {
        "player_name": "Test Hitter",
        "bat_speed": 69.0,
        "exit_velocity": 91.0,
        "smash_factor": 1.20,
        "zone_contact": 0.82,
        "chase_rate": 0.30,
        "swing_decision_score": 0.68,
        "attack_angle": 12.0,
        "high_fastball_score": 0.50,
        "breaking_ball_score": 0.50,
    }


def test_assessment_returns_domains():
    result = assess_hitter(sample_player())
    assert set(result["domain_scores"]) == {"Power", "Bat-to-ball", "Swing decisions"}
    assert result["limiting_factor"] in result["domain_scores"]


def test_plan_matches_limiting_factor():
    result = assess_hitter(sample_player())
    plan = build_development_plan(result["limiting_factor"])
    assert len(plan) >= 2


def test_session_has_time():
    result = assess_hitter(sample_player())
    session = build_session_plan(result["limiting_factor"], 75)
    assert session["Minutes"].sum() >= 75
