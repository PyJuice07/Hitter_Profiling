from __future__ import annotations


def athlete_report(player: dict, assessment: dict) -> str:
    domains = assessment["domain_scores"]
    ranked = sorted(domains.items(), key=lambda item: item[1], reverse=True)
    strength = ranked[0][0]
    limiter = assessment["limiting_factor"]

    return f"""
### Athlete development summary

**Athlete:** {player['player_name']}

Your strongest current domain is **{strength}**. The primary development opportunity is
**{limiter}**.

Current profile:

- Power score: **{domains['Power']:.0%}**
- Bat-to-ball score: **{domains['Bat-to-ball']:.0%}**
- Swing-decision score: **{domains['Swing decisions']:.0%}**
- Composite development score: **{assessment['overall_score']:.0%}**

The training plan will place the largest dose on **{limiter.lower()}**, while preserving
your existing strengths. The goal is not to force a generic swing model. The goal is to
manipulate the task and environment so that you discover a more effective solution.

**Retest criteria:** compare the same metrics under the same task conditions after the
training block. We will judge adaptation by both metric change and transfer into
representative competition.
"""


def coach_case_study(player: dict, assessment: dict) -> str:
    return f"""
### Coach-facing case study

**Problem:** The athlete's lowest assessed domain is
**{assessment['limiting_factor']}**.

**Evidence:** Bat speed {player['bat_speed']:.1f} mph; exit velocity
{player['exit_velocity']:.1f} mph; smash factor {player['smash_factor']:.3f};
zone contact {player['zone_contact']:.1%}; chase rate {player['chase_rate']:.1%};
swing-decision score {player['swing_decision_score']:.1%}.

**Intervention logic:** Prioritize the limiting skill with external-focus constraints,
representative variability, objective feedback, and a defined retest. Avoid excessive
mechanical cueing unless the athlete cannot solve the task through environmental design.

**Communication:** Explain the objective in athlete language, ask what the hitter
perceives, provide one actionable cue when necessary, and preserve ownership.

**Evaluation:** Track process metrics, outcome metrics, subjective athlete feedback, and
transfer into competitive at-bats.
"""
