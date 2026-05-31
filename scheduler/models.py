from dataclasses import dataclass
from dataclasses import field


@dataclass
class Bus:

    bus_id: str
    operator: str
    direction: str
    departure: str

    charge_stations: list = field(default_factory=list)

    total_wait: int = 0

    arrival_time: str = ""


@dataclass
class ChargingEvent:

    bus_id: str

    station: str

    arrival_minute: int

    start_charge_minute: int

    end_charge_minute: int

    wait_time: int