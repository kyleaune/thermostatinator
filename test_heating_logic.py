
from heating_logic import (
    choose_temperature_mode,
    choose_comfort_profile,
)


def test_temperature_thresholds():

    assert choose_temperature_mode(40, "cold") == "normal"
    assert choose_temperature_mode(37, "cold") == "normal"

    assert choose_temperature_mode(35, "normal") == "cold"
    assert choose_temperature_mode(34, "normal") == "cold"


def test_hysteresis():

    # Previously cold: remain cold inside transition band
    assert choose_temperature_mode(36, "cold") == "cold"

    # Previously normal: remain normal inside transition band
    assert choose_temperature_mode(36, "normal") == "normal"


def test_missing_temperature():

    assert choose_temperature_mode(None, "cold") == "cold"


def test_comfort_profiles():

    assert choose_comfort_profile(40, "home", "cold") == "Home"
    assert choose_comfort_profile(35, "home", "normal") == "Home Cold"

    assert choose_comfort_profile(40, "away", "cold") == "Away"
    assert choose_comfort_profile(35, "sleep", "normal") == "Sleep Cold"


if __name__ == "__main__":

    test_temperature_thresholds()
    test_hysteresis()
    test_missing_temperature()
    test_comfort_profiles()

    print("All tests passed!")
