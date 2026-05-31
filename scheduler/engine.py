from scheduler.constants import (
    CHARGING_TIME
)

from scheduler.utils import (
    to_minutes,
    to_time
)

from scheduler.planner import (
    get_charge_plan
)

from scheduler.rules import (
    PriorityRule
)


class SchedulerEngine:

    def __init__(
        self,
        scenario
    ):

        self.scenario = scenario

        self.weights = scenario["weights"]

        self.station_available = {
            "A": 0,
            "B": 0,
            "C": 0,
            "D": 0
        }

        self.rule = PriorityRule()

    def run(self):

        buses = self.scenario["buses"]

        buses = sorted(
            buses,
            key=lambda x:
            to_minutes(
                x["departure"]
            )
        )

        operator_counts = {}

        bus_timetable = []

        station_schedule = {
            "A": [],
            "B": [],
            "C": [],
            "D": []
        }

        total_wait = 0

        for bus in buses:

            operator_counts[
                bus["operator"]
            ] = (
                operator_counts.get(
                    bus["operator"],
                    0
                ) + 1
            )

            departure_min = to_minutes(
                bus["departure"]
            )

            plan = get_charge_plan(
                bus["direction"]
            )

            current_time = departure_min

            bus_wait = 0

            station_records = []

            for station in plan:

                arrival = current_time + 220

                charger_free = (
                    self.station_available[
                        station
                    ]
                )

                start_charge = max(
                    arrival,
                    charger_free
                )

                wait = (
                    start_charge
                    - arrival
                )

                end_charge = (
                    start_charge
                    + CHARGING_TIME
                )

                self.station_available[
                    station
                ] = end_charge

                station_schedule[
                    station
                ].append(
                    {
                        "bus_id":
                        bus["bus_id"],

                        "arrival":
                        to_time(
                            arrival
                        ),

                        "start_charge":
                        to_time(
                            start_charge
                        ),

                        "end_charge":
                        to_time(
                            end_charge
                        ),

                        "wait":
                        wait
                    }
                )

                station_records.append(
                    station
                )

                bus_wait += wait

                current_time = end_charge

            arrival_time = (
                current_time + 100
            )

            total_wait += bus_wait

            bus_timetable.append(
                {
                    "bus_id":
                    bus["bus_id"],

                    "operator":
                    bus["operator"],

                    "direction":
                    bus["direction"],

                    "departure":
                    bus["departure"],

                    "charge_plan":
                    " -> ".join(
                        station_records
                    ),

                    "total_wait":
                    bus_wait,

                    "arrival":
                    to_time(
                        arrival_time
                    )
                }
            )

        avg_wait = 0

        if len(bus_timetable):

            avg_wait = (
                total_wait
                /
                len(bus_timetable)
            )

        return {

            "bus_timetable":
            bus_timetable,

            "station_schedule":
            station_schedule,

            "summary":
            {
                "total_buses":
                len(bus_timetable),

                "total_wait":
                total_wait,

                "avg_wait":
                avg_wait
            }
        }