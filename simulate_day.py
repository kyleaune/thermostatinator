
from heating_logic import choose_temperature_mode

# Simulated outdoor temperatures throughout the day
daily_temperatures = [
    (6, 30),
    (8, 33),
    (10, 36),
    (12, 38),
    (14, 40),
    (16, 36),
    (18, 34),
    (20, 32),
]

# Start with the normal profile
current_mode = "normal"

print("\nTHERMOSTATINATOR - DAILY SIMULATION")
print("-----------------------------------")

for hour, outdoor_temp in daily_temperatures:

    current_mode = choose_temperature_mode(
        outdoor_temp,
        current_mode
    )

    print(
        f"{hour:02d}:00 | "
        f"Outdoor: {outdoor_temp:2d}°F | "
        f"Profile: {current_mode.upper()}"
    )
