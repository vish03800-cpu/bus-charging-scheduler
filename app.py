import streamlit as st
import pandas as pd
import json
import os

from scheduler.engine import SchedulerEngine

st.set_page_config(
    page_title="Bus Charging Scheduler",
    layout="wide"
)

st.title("🚌 Bus Charging Scheduler")

SCENARIO_DIR = "scenarios"

scenario_files = sorted(
    [f for f in os.listdir(SCENARIO_DIR) if f.endswith(".json")]
)

selected_scenario = st.selectbox(
    "Select Scenario",
    scenario_files
)

scenario_path = os.path.join(
    SCENARIO_DIR,
    selected_scenario
)

with open(scenario_path, "r") as f:
    scenario = json.load(f)

st.subheader("Scenario Input")

input_df = pd.DataFrame(
    scenario["buses"]
)

st.dataframe(
    input_df,
    use_container_width=True
)

weights = scenario["weights"]

st.subheader("Weights")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Individual",
        weights["individual"]
    )

with col2:
    st.metric(
        "Operator",
        weights["operator"]
    )

with col3:
    st.metric(
        "Overall",
        weights["overall"]
    )

engine = SchedulerEngine(
    scenario
)

results = engine.run()

st.divider()

st.subheader("Per Bus Timetable")

bus_df = pd.DataFrame(
    results["bus_timetable"]
)

st.dataframe(
    bus_df,
    use_container_width=True
)

st.divider()

st.subheader("Per Station Schedule")

for station, records in results["station_schedule"].items():

    st.markdown(
        f"### Station {station}"
    )

    station_df = pd.DataFrame(records)

    st.dataframe(
        station_df,
        use_container_width=True
    )

st.divider()

st.subheader("Summary")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "Total Buses",
        results["summary"]["total_buses"]
    )

with c2:
    st.metric(
        "Total Wait",
        f'{results["summary"]["total_wait"]} min'
    )

with c3:
    st.metric(
        "Average Wait",
        f'{results["summary"]["avg_wait"]:.2f} min'
    )