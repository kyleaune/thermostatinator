
# thermostatinator - heating decision engine

# Outdoor temperature thresholds (Fahrenheit)
COLD_THRESHOLD = 35
NORMAL_THRESHOLD = 37

# Ecobee comfort profile mapping
COMFORT_PROFILES = {
    "home": {
        "normal": "Home",
        "cold": "Home Cold",
    },
    "away": {
        "normal": "Away",
        "cold": "Away Cold",
    },
    "sleep": {
        "normal": "Sleep",
        "cold": "Sleep Cold",
    },
}


def choose_temperature_mode(outdoor_temp, previous_mode):
    """
    Select normal or cold based on outdoor temperature.

    At or below 35°F: cold
    At or above 37°F: normal
    Between thresholds: retain previous mode
    """

    if outdoor_temp is None:
        return previous_mode

    if outdoor_temp <= COLD_THRESHOLD:
        return "cold"

    if outdoor_temp >= NORMAL_THRESHOLD:
        return "normal"

    return previous_mode


def choose_comfort_profile(outdoor_temp, scheduled_mode, previous_mode):
    """
    Return the appropriate Ecobee comfort profile.
    """

    scheduled_mode = scheduled_mode.lower()

    if scheduled_mode not in COMFORT_PROFILES:
        raise ValueError(f"Unknown scheduled mode: {scheduled_mode}")

    temperature_mode = choose_temperature_mode(
        outdoor_temp,
        previous_mode
    )

    return COMFORT_PROFILES[scheduled_mode][temperature_mode]
