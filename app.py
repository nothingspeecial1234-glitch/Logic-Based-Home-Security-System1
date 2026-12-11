
import streamlit as st
from main import HomeSecuritySystem

st.set_page_config(
    page_title="Home Security System",
    page_icon="🏠",
    layout="wide"
)

security = HomeSecuritySystem()

st.title("🏠 Logic-Based Home Security System")
st.caption("Smart Home Monitoring Dashboard using Propositional Logic")

st.divider()

st.subheader("Security Monitoring Dashboard")

scenarios = {
    "All Clear": {"day", "home_mode"},
    "Intrusion Attempt": {
        "motion", "night", "door_open", "away_mode"
    },
    "Fire Detection": {
        "smoke_detected", "high_temperature"
    },
    "False Positive": {
        "motion", "day", "home_mode"
    }
}

selected = st.selectbox(
    "Select Security Scenario",
    list(scenarios.keys())
)

if st.button("▶ Run Security Check", type="primary"):
    facts = set(scenarios[selected])
    inferred = set(facts)
    logs = []

    changed = True

    while changed:
        changed = False

        for conditions, conclusion in security.rules:
            if conditions.issubset(inferred):
                if conclusion not in inferred:
                    inferred.add(conclusion)
                    logs.append(
                        f"{conditions} → {conclusion}"
                    )
                    changed = True

    st.divider()

    st.subheader("📡 Sensor Information")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Initial Sensor Facts**")
        for fact in sorted(facts):
            st.write("•", fact)

    with col2:
        st.write("**Inferred Facts**")
        for fact in sorted(inferred):
            st.write("•", fact)

    st.subheader("🧠 Forward Chaining Process")

    if logs:
        for log in logs:
            st.code(log)
    else:
        st.info("No new facts inferred.")

    st.subheader("🚨 Final Security Decision")

    if "alarm_triggered" in inferred:
        st.error("ALARM TRIGGERED!")
    else:
        st.success("HOME IS SAFE - NO ALARM")

    if "notification_sent" in inferred:
        st.warning("📱 Notification Sent!")

    st.divider()
    st.caption("Logic-Based Home Security System | Python Project")
