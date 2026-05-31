from datetime import datetime


def to_minutes(time_string):
    dt = datetime.strptime(
        time_string,
        "%H:%M"
    )

    return dt.hour * 60 + dt.minute


def to_time(minutes):

    hours = minutes // 60
    mins = minutes % 60

    return f"{hours:02d}:{mins:02d}"