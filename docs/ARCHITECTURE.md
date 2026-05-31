# Architecture

## Scheduling Approach

The system uses a rule-driven scheduling framework.

The scheduling engine processes buses in departure order and allocates charging slots while enforcing hard constraints.

This approach was chosen because:

* Easy to extend
* Easy to tune
* Suitable for future business rules
* Supports scaling without rewriting the engine

---

## Core Components

### UI Layer

File:

```text
app.py
```

Responsibilities:

* Load scenarios
* Execute scheduler
* Display results

---

### Scheduler Engine

File:

```text
scheduler/engine.py
```

Responsibilities:

* Generate charging plans
* Allocate charger slots
* Calculate wait times
* Calculate arrival times

---

### Rules Layer

File:

```text
scheduler/rules.py
```

Responsibilities:

* Battery constraints
* Charger constraints
* Future business constraints

---

### Data Model

File:

```text
scheduler/models.py
```

Responsibilities:

* Bus representation
* Station representation
* Schedule representation

---

## Data Structure Design

Scenario files contain:

* buses
* stations
* route information
* scheduling weights

Example:

```json
{
  "weights": {
    "individual": 1.0,
    "operator": 1.0,
    "overall": 1.0
  },
  "buses": [...]
}
```

---

## Future Changes Anticipated

### More Stations

No code changes.

Add station data to scenario file.

---

### Multiple Chargers Per Station

Add charger_count field.

Engine automatically uses configured value.

---

### New Operators

No code changes.

Add operator name in scenario.

---

### New Routes

Add route configuration to scenario.

No scheduler rewrite required.

---

### Priority Buses

Add:

```json
{
  "priority": true
}
```

Use a new scheduling rule.

---

### Driver Shift Constraints

Add shift metadata.

Implement new rule only.

---

### Electricity Cost Optimization

Add time-based cost profile.

Implement cost rule.

---

### Shared Routes

Add route identifiers.

Engine remains unchanged.

---

## Weight Tunability

Weights are stored in scenario files.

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

No code modifications are required.

---

## Adding A New Rule

Example:

```python
class PriorityRule:
    def evaluate(self, bus):
        return bus.priority
```

Register the rule inside engine.

No changes to UI or data model required.

---

## Assumptions

* Fixed charging duration
* Fixed vehicle speed
* Full recharge every session
* Single route
* One charger per station
* Deterministic scheduling
