def choose_profile(outdoor_temp, current_mode):

    if outdoor_temp <= 36:
        return "cold"

    elif outdoor_temp >= 37:
        return "normal"

    else:
        return current_mode


# Test the logic
temperatures = [40, 37, 36, 35, 37, 38]

previous_profile = "normal"

for temp in temperatures:
    selected = choose_profile(temp, previous_profile)

    print(f"Outdoor: {temp}°F | Profile: {selected}")

    previous_profile = selected