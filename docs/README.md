# Bus Charging Scheduler

## Overview

This project simulates charging schedules for electric buses operating between Bengaluru and Kochi.

The scheduler assigns charging stations, charging order, waiting times, and arrival times while respecting battery constraints and charger availability.

Built using:

* Python
* Streamlit
* JSON scenario files

---

## Features

* Scenario based simulation
* Configurable scheduling weights
* Per-bus timetable
* Per-station charging schedule
* Extensible architecture
* Streamlit web UI

---

## Project Structure

```text
bus-charging-scheduler/

app.py

scheduler/
    engine.py
    planner.py
    rules.py
    models.py
    constants.py
    utils.py

scenarios/
    scenario_1.json
    scenario_2.json
    scenario_3.json
    scenario_4.json
    scenario_5.json
```

---

## Run Locally

Create virtual environment:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run application:

```bash
streamlit run app.py
```

---

## Changing Weights

Weights are defined inside scenario files.

Example:

```json
{
  "weights": {
    "individual": 1.0,
    "operator": 2.0,
    "overall": 1.0
  }
}
```

Changing values requires no code modifications.

---

## Adding New Rules

Create a new rule in:

```python
scheduler/rules.py
```

Register the rule inside scheduler engine.

No UI changes required.

---

## Assumptions

* Charging always fills battery to 100%
* Charging duration is fixed at 25 minutes
* All buses travel at constant speed
* One charger per station
* Endpoints are not charging bottlenecks
