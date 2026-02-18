import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Burnout Predictor", page_icon="🧠🔥", layout="wide")

st.title("🧠🔥 Burnout Predictor")
st.caption("A fast, no-fluff burnout risk screener. Not a diagnosis. Just a *warning light* before your brain engine throws a tantrum.")

st.markdown("---")

# -----------------------------
# Helper functions
# -----------------------------
def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))

def risk_bucket(score):
    if score < 0.35:
        return "Low", "✅"
    elif score < 0.65:
        return "Medium", "⚠️"
    else:
        return "High", "🚨"

def explain(drivers):
    # drivers: list of tuples (name, impact)
    drivers = sorted(drivers, key=lambda x: x[1], reverse=True)[:4]
    lines = []
    for name, impact in drivers:
        if impact <= 0:
            continue
        lines.append(f"- **{name}** is pushing risk up.")
    if not lines:
        lines = ["- Nothing spiking hard. Keep it steady."]
    return "\n".join(lines)

# -----------------------------
# Sidebar inputs
# -----------------------------
st.sidebar.header("📌 Inputs")

with st.sidebar.expander("Workload", expanded=True):
    weekly_hours = st.slider("Weekly work/study hours", 0, 100, 55, 1)
    workload = st.slider("Workload intensity (1 chill → 10 chaos)", 1, 10, 7, 1)
    role_clarity = st.slider("Role clarity (1 confused → 10 clear)", 1, 10, 5, 1)

with st.sidebar.expander("Recovery", expanded=True):
    sleep_hours = st.slider("Sleep per night (hours)", 0.0, 12.0, 6.0, 0.5)
    breaks = st.slider("Break quality (1 none → 10 real breaks)", 1, 10, 4, 1)
    exercise_days = st.slider("Exercise/movement days per week", 0, 7, 2, 1)

with st.sidebar.expander("Stress + Support", expanded=True):
    stress = st.slider("Stress level (1 okay → 10 drowning)", 1, 10, 8, 1)
    support = st.slider("Social/manager support (1 none → 10 strong)", 1, 10, 4, 1)
    autonomy = st.slider("Autonomy/control (1 trapped → 10 in charge)", 1, 10, 4, 1)

st.sidebar.header("⚙️ Settings")
show_math = st.sidebar.toggle("Show scoring breakdown", value=False)

# -----------------------------
# Transparent risk scoring (fast + explainable)
# -----------------------------
# Normalize inputs to 0..1 and compute weighted risk.
# Higher = worse for some, better for others.
hours_norm = clamp((weekly_hours - 35) / (80 - 35))            # 35→0, 80→1
workload_norm = clamp((workload - 1) / 9)
stress_norm = clamp((stress - 1) / 9)

sleep_bad = clamp((7.5 - sleep_hours) / 5.5)                  # 7.5 good, <2 brutal
breaks_bad = clamp((10 - breaks) / 9)
support_bad = clamp((10 - support) / 9)
autonomy_bad = clamp((10 - autonomy) / 9)
clarity_bad = clamp((10 - role_clarity) / 9)
exercise_bad = clamp((4 - exercise_days) / 4)                 # 4+ days good-ish

# Weights (tuned for sanity: stress, sleep, workload dominate)
weights = {
    "High stress": 0.22,
    "Low sleep": 0.20,
    "Long hours": 0.16,
    "Workload intensity": 0.12,
    "Poor breaks": 0.10,
    "Low support": 0.08,
    "Low autonomy": 0.06,
    "Low role clarity": 0.04,
    "Low movement": 0.02,
}

components = {
    "High stress": stress_norm,
    "Low sleep": sleep_bad,
    "Long hours": hours_norm,
    "Workload intensity": workload_norm,
    "Poor breaks": breaks_bad,
    "Low support": support_bad,
    "Low autonomy": autonomy_bad,
    "Low role clarity": clarity_bad,
    "Low movement": exercise_bad,
}

raw_score = sum(weights[k] * components[k] for k in weights.keys())
score = clamp(raw_score)

label, icon = risk_bucket(score)

# -----------------------------
# Main layout
# -----------------------------
left, right = st.columns([1.2, 0.8])

with left:
    st.subheader("📈 Your Burnout Risk")
    st.metric("Risk Score", f"{score:.2f}", help="0 = low risk, 1 = high risk (screening score).")
    st.markdown(f"### {icon} **{label} Risk**")

    if label == "Low":
        st.success("You’re not currently screaming internally (love that). Keep protecting sleep + breaks.")
    elif label == "Medium":
        st.warning("You’re in the danger zone where people *look fine* and then suddenly disappear for 3 weeks.")
    else:
        st.error("This is the ‘one more task and I dissolve into stardust’ range. Something needs to change.")

    st.markdown("### 🧠 What’s driving the score?")
    drivers = [(k, weights[k] * components[k]) for k in weights.keys()]
    st.markdown(explain(drivers))

    st.markdown("### 🛠️ 3 quick interventions (actually doable)")
    # Pick top drivers and suggest targeted actions
    top = sorted(drivers, key=lambda x: x[1], reverse=True)[:3]
    suggestions = []
    for name, _imp in top:
        if name == "Low sleep":
            suggestions.append("**Sleep patch:** pick ONE bedtime anchor (even if not perfect). Add a 20–30 min wind-down. No heroics.")
        elif name == "High stress":
            suggestions.append("**Stress drain:** write the top 3 stressors. For each: 'Can I delete, delay, delegate, or diminish?'")
        elif name == "Long hours":
            suggestions.append("**Hours cap:** set a hard stop time. Your brain needs an 'off switch' or it will force one.")
        elif name == "Workload intensity":
            suggestions.append("**Triage:** pick 1 'must win' task today, 2 'nice to have', and park the rest.")
        elif name == "Poor breaks":
            suggestions.append("**Break upgrade:** 2 breaks daily, 10 minutes each, no phone. Walk, stretch, stare at a wall. Be a mystic.")
        elif name == "Low support":
            suggestions.append("**Support ping:** message one person: 'Can I vent for 5 minutes?' Humans are not optional hardware.")
        elif name == "Low autonomy":
            suggestions.append("**Control reclaim:** choose 1 thing you can control today: schedule, environment, task order, or boundaries.")
        elif name == "Low role clarity":
            suggestions.append("**Clarify:** write what 'done' means for your main task in one sentence. Confusion burns fuel.")
        elif name == "Low movement":
            suggestions.append("**Movement snack:** 8 minutes. That’s it. You’re not training for the Olympics, you’re rebooting your nervous system.")
    # De-dupe + show 3
    uniq = []
    for s in suggestions:
        if s not in uniq:
            uniq.append(s)
    for s in uniq[:3]:
        st.write("- " + s)

with right:
    st.subheader("🧾 Snapshot")
    snapshot = pd.DataFrame(
        {
            "Metric": list(components.keys()),
            "Value (0-1)": [round(components[k], 3) for k in components.keys()],
            "Weight": [weights[k] for k in components.keys()],
            "Weighted impact": [round(weights[k] * components[k], 3) for k in components.keys()],
        }
    )
    st.dataframe(snapshot.sort_values("Weighted impact", ascending=False), use_container_width=True)

    st.markdown("### ⚠️ Important Notes")
    st.caption(
        "This is a screening tool, not a medical diagnosis. Burnout can overlap with depression, anxiety, thyroid issues, anemia, vitamin deficiencies, and sleep disorders. If you're crashing hard or symptoms are persistent, consider professional help."
    )

    if show_math:
        st.markdown("### 🧮 Scoring Breakdown")
        st.code(f"Raw score = {raw_score:.4f}\nClamped score = {score:.4f}")

st.markdown("---")
st.caption("Built for people who refuse to 'push through' until their brain blue-screens. 🔥🧠")