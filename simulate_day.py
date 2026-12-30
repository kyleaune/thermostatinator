
from heating_logic import choose_temperature_mode, COMFORT_PROFILES


def simulate_schedule(name, conditions):
    current_temperature_mode = "normal"

    print(f"\n{name}")
    print("=" * 75)
    print(
        f"{'Time':<10}"
        f"{'Outdoor':<12}"
        f"{'Scheduled':<12}"
        f"{'Temp Mode':<12}"
        f"{'Ecobee Profile'}"
    )
    print("-" * 75)

    for time, outdoor_temp, scheduled_mode in conditions:
        current_temperature_mode = choose_temperature_mode(
            outdoor_temp,
            current_temperature_mode
        )

        selected_profile = COMFORT_PROFILES[scheduled_mode][
            current_temperature_mode
        ]

        print(
            f"{time:<10}"
            f"{outdoor_temp:<12}"
            f"{scheduled_mode:<12}"
            f"{current_temperature_mode:<12}"
            f"{selected_profile}"
        )


weekday = [
    ("5:30 AM", 30, "home"),
    ("7:00 AM", 32, "home"),
    ("8:00 AM", 34, "away"),
    ("10:00 AM", 36, "away"),
    ("12:00 PM", 38, "away"),
    ("2:00 PM", 36, "away"),
    ("4:30 PM", 34, "home"),
    ("6:00 PM", 33, "home"),
    ("9:00 PM", 36, "sleep"),
    ("11:00 PM", 32, "sleep"),
]

weekend = [
    ("7:00 AM", 34, "home"),
    ("9:00 AM", 36, "home"),
    ("11:00 AM", 38, "home"),
    ("2:00 PM", 36, "home"),
    ("5:00 PM", 34, "home"),
    ("8:00 PM", 33, "home"),
    ("10:00 PM", 36, "sleep"),
    ("11:00 PM", 32, "sleep"),
]

simulate_schedule("WEEKDAY SIMULATION", weekday)
simulate_schedule("WEEKEND SIMULATION", weekend)
