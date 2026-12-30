
# Thermostatinator

Home heating automation using Home Assistant, an Ecobee Smart Thermostat Enhanced, and outdoor temperature data.

## Project Goals

- Automate Ecobee comfort profile selection based on outdoor temperature.
- Preserve existing Home, Away, and Sleep schedules.
- Use outdoor temperature thresholds with hysteresis.
- Coordinate thermostat settings with supplemental pellet stove and gas fireplace heating.
- Maintain safe heat pump operating limits.

## Hardware

- Raspberry Pi 4 Model B (2GB)
- Ecobee Smart Thermostat Enhanced
- Home Assistant OS
- SanDisk 32GB High Endurance microSD

## Current Heating Logic

| Outdoor Temperature | Profile |
|---|---|
| 36°F or below | Cold |
| 37°F or above | Normal |

Temperatures between switching thresholds retain the previous profile.

## Project Status

Initial development and testing.
