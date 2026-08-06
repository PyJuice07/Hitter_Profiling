from __future__ import annotations
import pandas as pd

DRILL_LIBRARY = {
    "Power": [
        {
            "drill": "Overload/underload intent swings",
            "constraint": "Alternate heavy, game, and light implements with radar feedback",
            "dose": "3 rounds × 4 swings each implement",
            "measure": "Peak and average bat speed",
            "coach_focus": "External intent: move the barrel fast while maintaining contact quality",
        },
        {
            "drill": "High-intent machine round",
            "constraint": "Short competitive round; terminate if bat speed drops materially",
            "dose": "2 rounds × 6 swings",
            "measure": "Bat speed and top-third exit velocity",
            "coach_focus": "Protect intent and recovery; avoid accumulating low-quality fatigue reps",
        },
    ],
    "Bat-to-ball": [
        {
            "drill": "Variable-location contact challenge",
            "constraint": "Randomized locations with point-based center-contact scoring",
            "dose": "3 rounds × 8 pitches",
            "measure": "Smash factor and miss direction",
            "coach_focus": "Change task demands before adding mechanical cues",
        },
        {
            "drill": "Deep-contact constraint",
            "constraint": "Target opposite-center flight on firm pitches",
            "dose": "2 rounds × 8 pitches",
            "measure": "Contact depth, line-drive rate, smash factor",
            "coach_focus": "Use ball-flight intention to organize movement",
        },
    ],
    "Swing decisions": [
        {
            "drill": "Take/swing decision game",
            "constraint": "Only attack defined damage zones; score correct takes and swings",
            "dose": "4 rounds × 8 pitches",
            "measure": "Correct-decision rate and chase rate",
            "coach_focus": "Clarify the hitter's attack plan before the round",
        },
        {
            "drill": "Mixed-pitch recognition",
            "constraint": "Random fastball/breaking-ball sequence with late ball identification",
            "dose": "3 rounds × 10 pitches",
            "measure": "Decision latency and chase by pitch type",
            "coach_focus": "Preserve representative visual information and competition",
        },
    ],
}


def build_development_plan(limiting_factor: str) -> pd.DataFrame:
    return pd.DataFrame(DRILL_LIBRARY[limiting_factor])


def build_session_plan(limiting_factor: str, minutes: int = 75) -> pd.DataFrame:
    blocks = [
        {
            "Block": "Readiness and movement prep",
            "Minutes": 10,
            "Purpose": "Prepare movement, vision, and intent",
            "Data captured": "Readiness rating",
        },
        {
            "Block": "Calibration",
            "Minutes": 10,
            "Purpose": "Establish today's baseline and athlete feel",
            "Data captured": "Bat speed, EV, smash factor",
        },
        {
            "Block": DRILL_LIBRARY[limiting_factor][0]["drill"],
            "Minutes": 18,
            "Purpose": f"Primary intervention for {limiting_factor.lower()}",
            "Data captured": DRILL_LIBRARY[limiting_factor][0]["measure"],
        },
        {
            "Block": DRILL_LIBRARY[limiting_factor][1]["drill"],
            "Minutes": 17,
            "Purpose": "Secondary constraint and transfer",
            "Data captured": DRILL_LIBRARY[limiting_factor][1]["measure"],
        },
        {
            "Block": "Representative competition",
            "Minutes": 15,
            "Purpose": "Test transfer under game-like uncertainty",
            "Data captured": "Decision quality and contact result",
        },
        {
            "Block": "Debrief",
            "Minutes": 5,
            "Purpose": "Athlete reflection, one actionable cue, next-session target",
            "Data captured": "Athlete report and coach note",
        },
    ]
    current = sum(b["Minutes"] for b in blocks)
    blocks[-2]["Minutes"] += max(0, minutes - current)
    return pd.DataFrame(blocks)
