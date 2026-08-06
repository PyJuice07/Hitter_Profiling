# Hitting Development Lab

A portfolio application designed to showcase a modern, data-informed hitting coach.

The app demonstrates the complete coaching cycle:

```text
Assess
→ Diagnose
→ Prioritize
→ Prescribe
→ Coach
→ Retest
→ Communicate
```

## What the app showcases

- Evaluation of power, bat-to-ball skill, and swing decisions
- Player percentile profiles
- Limiting-factor diagnosis
- Drill and constraint selection
- Session-plan generation
- Individual development plans
- Longitudinal progress tracking
- Coaching communication and athlete-facing reports
- Transparent decision logic rather than unexplained recommendations

## Important limitation

The included athlete data and thresholds are synthetic demonstrations. This is a portfolio and instructional platform, not an official Driveline Baseball product or a substitute for validated internal data, professional medical review, or direct athlete assessment.

## Run

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
