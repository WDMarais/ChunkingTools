import random

# Predefined color groups that pair well together and avoid light tones
COLOR_GROUPS = {
    "warm": [
        "#e63946",  # red
        "#f1faee",  # off-white (avoid using this as a fill)
        "#ffb4a2",  # pastel pink
        "#d4a5a5",  # muted red
        "#2a9d8f",  # teal
        "#264653",  # dark blue-green
    ],
    "cool": [
        "#1d3557",  # deep blue
        "#457b9d",  # blue
        "#a8dadc",  # pale blue
        "#e9c46a",  # mustard
        "#f4a261",  # orange
    ],
    "neutral": [
        "#343a40",  # dark gray
        "#495057",  # medium gray
        "#adb5bd",  # light gray
        "#6c757d",  # slate gray
        "#f8f9fa",  # off-white
    ],
    "earthy": [
        "#7f4f24",  # brown
        "#d68c28",  # mustard yellow
        "#8e7d6f",  # tan
        "#a8a77f",  # olive green
        "#6b8e23",  # olive green
    ],
}


def assign_colors_to_ids(ids_to_include):
    """
    Generate a sequential color mapping for the given IDs, ensuring no duplicates and
    avoiding light colors for readability on light backgrounds.
    """
    available_colors = []

    # Gather all colors, excluding very light colors like whites or light grays
    for group in COLOR_GROUPS.values():
        for color in group:
            if not is_light_color(color):
                available_colors.append(color)

    # Shuffle the list of available colors to ensure randomness
    random.shuffle(available_colors)

    color_map = {}
    for i, id in enumerate(ids_to_include):
        # Ensure no duplicates are selected
        if i < len(available_colors):
            color_map[id] = available_colors[i]

    return color_map


def is_light_color(color_hex):
    """
    Determines if a given color is light by checking its brightness. 
    If the brightness is above a threshold, it's considered a light color.
    """
    # Convert hex to RGB
    color_rgb = hex_to_rgb(color_hex)
    brightness = (
        0.299 * color_rgb[0] + 0.587 * color_rgb[1] + 0.114 * color_rgb[2]
    )  # Standard brightness formula

    # Consider colors with brightness above 200 as "light"
    return brightness > 200


def hex_to_rgb(hex_color):
    """
    Convert a hex color to RGB.
    """
    hex_color = hex_color.lstrip('#')
    return (
        int(hex_color[0:2], 16),
        int(hex_color[2:4], 16),
        int(hex_color[4:6], 16)
    )
