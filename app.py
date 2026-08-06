from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from src.assessment import assess_hitter, percentile_profile
from src.programming import build_development_plan, build_session_plan
from src.reporting import athlete_report, coach_case_study

st.set_page_config(
    page_title="Hitting Development Lab",
    page_icon="⚾",
    layout="wide",
)

st.title("⚾ Hitting Development Lab")
st.caption(
    "A portfolio application demonstrating assessment, diagnosis, programming, "
    "constraint design, progress tracking, and athlete communication."
)

st.info(
    "Independent portfolio project. The included data and thresholds are synthetic "
    "and are not an official Driveline Baseball system."
)

@st.cache_data
def load_history():
    frame = pd.read_csv("data/demo_hitter_history.csv")
    frame["date"] = pd.to_datetime(frame["date"])
    return frame

history = load_history()

if "player" not in st.session_state:
    latest = history[history["player"] == "Jordan Vega"].sort_values("date").iloc[-1]
    st.session_state.player = {
        "player_name": "Jordan Vega",
        "bat_speed": float(latest["bat_speed"]),
        "exit_velocity": float(latest["exit_velocity"]),
        "smash_factor": float(latest["smash_factor"]),
        "zone_contact": float(latest["zone_contact"]),
        "chase_rate": float(latest["chase_rate"]),
        "attack_angle": float(latest["attack_angle"]),
        "high_fastball_score": float(latest["high_fastball_score"]),
        "breaking_ball_score": float(latest["breaking_ball_score"]),
        "swing_decision_score": float(latest["swing_decision_score"]),
    }

page = st.sidebar.radio(
    "Coach workspace",
    [
        "Coach Dashboard",
        "Hitter Assessment",
        "Development Plan",
        "Session Designer",
        "Progress Monitoring",
        "Case Study",
        "Coaching Philosophy",
    ],
)

def render_assessment():
    player = st.session_state.player
    assessment = assess_hitter(player)
    return player, assessment

if page == "Coach Dashboard":
    st.header("Coach Dashboard")
    player, assessment = render_assessment()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Athlete", player["player_name"])
    c2.metric("Composite score", f"{assessment['overall_score']:.0%}")
    c3.metric("Primary strength", max(assessment["domain_scores"], key=assessment["domain_scores"].get))
    c4.metric("Priority", assessment["limiting_factor"])

    st.subheader("Development domains")
    domain_df = pd.DataFrame(
        assessment["domain_scores"].items(),
        columns=["Domain", "Score"],
    )
    st.dataframe(domain_df, use_container_width=True, hide_index=True)

    st.subheader("Coaching workflow")
    st.code(
        """Assess
→ Identify the limiting skill
→ Select a task constraint
→ Define dosage and feedback
→ Train under representative variability
→ Retest
→ Communicate the result""",
        language="text",
    )

elif page == "Hitter Assessment":
    st.header("Hitter Assessment")
    p = st.session_state.player

    with st.form("assessment_form"):
        c1, c2, c3 = st.columns(3)
        player_name = c1.text_input("Athlete", p["player_name"])
        bat_speed = c2.number_input("Bat speed (mph)", 40.0, 100.0, p["bat_speed"], 0.1)
        exit_velocity = c3.number_input("Exit velocity (mph)", 40.0, 125.0, p["exit_velocity"], 0.1)

        smash_factor = c1.number_input("Smash factor", 0.80, 1.60, p["smash_factor"], 0.001)
        zone_contact = c2.slider("Zone contact", 0.0, 1.0, p["zone_contact"], 0.005)
        chase_rate = c3.slider("Chase rate", 0.0, 1.0, p["chase_rate"], 0.005)

        attack_angle = c1.number_input("Attack angle", -20.0, 45.0, p["attack_angle"], 0.5)
        high_fastball_score = c2.slider("High-fastball performance", 0.0, 1.0, p["high_fastball_score"], 0.01)
        breaking_ball_score = c3.slider("Breaking-ball performance", 0.0, 1.0, p["breaking_ball_score"], 0.01)
        swing_decision_score = c1.slider("Swing-decision score", 0.0, 1.0, p["swing_decision_score"], 0.01)

        submitted = st.form_submit_button("Assess hitter")

    if submitted:
        st.session_state.player = {
            "player_name": player_name,
            "bat_speed": bat_speed,
            "exit_velocity": exit_velocity,
            "smash_factor": smash_factor,
            "zone_contact": zone_contact,
            "chase_rate": chase_rate,
            "attack_angle": attack_angle,
            "high_fastball_score": high_fastball_score,
            "breaking_ball_score": breaking_ball_score,
            "swing_decision_score": swing_decision_score,
        }

    player, assessment = render_assessment()
    c1, c2, c3 = st.columns(3)
    for column, (domain, score) in zip([c1, c2, c3], assessment["domain_scores"].items()):
        column.metric(domain, f"{score:.0%}")

    st.subheader(f"Primary development opportunity: {assessment['limiting_factor']}")
    st.dataframe(
        percentile_profile(history, player),
        use_container_width=True,
        hide_index=True,
    )
    st.markdown(athlete_report(player, assessment))

elif page == "Development Plan":
    st.header("Individual Development Plan")
    player, assessment = render_assessment()

    st.subheader(f"Priority domain: {assessment['limiting_factor']}")
    plan = build_development_plan(assessment["limiting_factor"])
    st.dataframe(plan, use_container_width=True, hide_index=True)

    st.subheader("Programming principles")
    st.markdown(
        """
- Train the limiting skill without abandoning existing strengths.
- Manipulate intent, task, equipment, location, velocity, and competition before relying on internal mechanical cues.
- Capture one or two meaningful metrics per block rather than measuring everything.
- Stop high-intent work when movement quality or output materially deteriorates.
- Retest under the same conditions used at baseline.
"""
    )

elif page == "Session Designer":
    st.header("Session Designer")
    player, assessment = render_assessment()

    minutes = st.slider("Session length", 60, 120, 75, 5)
    plan = build_session_plan(assessment["limiting_factor"], minutes)
    st.dataframe(plan, use_container_width=True, hide_index=True)

    st.subheader("Coach language")
    st.write(
        "Primary objective: create a training environment that forces improvement in "
        f"{assessment['limiting_factor'].lower()} while allowing the athlete to retain ownership."
    )

elif page == "Progress Monitoring":
    st.header("Progress Monitoring")
    athlete = st.selectbox("Athlete", sorted(history["player"].unique()))
    metric = st.selectbox(
        "Metric",
        [
            "bat_speed",
            "exit_velocity",
            "smash_factor",
            "zone_contact",
            "chase_rate",
            "swing_decision_score",
            "high_fastball_score",
            "breaking_ball_score",
        ],
    )

    athlete_history = history[history["player"] == athlete].sort_values("date")
    fig, ax = plt.subplots()
    ax.plot(athlete_history["date"], athlete_history[metric], marker="o")
    ax.set_xlabel("Date")
    ax.set_ylabel(metric.replace("_", " ").title())
    ax.tick_params(axis="x", rotation=45)
    st.pyplot(fig)

    first = float(athlete_history.iloc[0][metric])
    last = float(athlete_history.iloc[-1][metric])
    change = last - first
    st.metric("Training-block change", f"{change:+.3f}")

    st.dataframe(athlete_history, use_container_width=True, hide_index=True)

elif page == "Case Study":
    st.header("Portfolio Case Study")
    player, assessment = render_assessment()
    st.markdown(coach_case_study(player, assessment))


elif page == "Coaching Philosophy":
    st.header("Coaching Philosophy")
    st.markdown(
        """
### 1. The athlete is not a collection of isolated metrics

Technology should clarify the problem, not replace observation, conversation, and competitive context.

### 2. Diagnose the limiting skill

I organize hitting development around power, bat-to-ball skill, and swing decisions. The training dose follows the athlete's most important constraint.

### 3. Design the environment

Before prescribing a body-part cue, I change the task: intent, pitch shape, velocity, location, implement, scoring, visual information, or competition.

### 4. Measure adaptation and transfer

A metric improvement matters only when it survives representative uncertainty and contributes to better at-bats.

### 5. Communicate with precision and restraint

The coach listens, explains the objective, provides the smallest useful intervention, and helps the athlete develop ownership.

### 6. Remain falsifiable

Every plan contains a baseline, hypothesis, intervention, expected adaptation, retest, and decision rule. When the evidence disagrees with the plan, the plan changes.
"""
    )
