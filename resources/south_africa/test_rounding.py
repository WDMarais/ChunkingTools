from lxml import etree


def round_to_1_percent(value):
    """Round a number to the nearest 1% (0.01)."""
    return round(value, 2)


def round_path_d_values(d_value):
    """Round numbers in path 'd' attribute to the nearest 1% (0.01)."""
    rounded_tokens = []
    current_number = ""
    for char in d_value:
        if char.isdigit() or char in "-.":  # Check if char is numeric
            current_number += char
        else:
            if current_number:
                rounded = str(round_to_1_percent(float(current_number)))
                rounded_tokens.append(rounded)
                current_number = ""
            # Add non-numeric characters (e.g., commands or delimiters) as-is
            rounded_tokens.append(char)

    # Handle any remaining number after the loop
    if current_number:
        rounded = str(round_to_1_percent(float(current_number)))
        rounded_tokens.append(rounded)

    return "".join(rounded_tokens)


def process_svg(file_path):
    """Load an SVG, round path data, and save the modified SVG."""
    # Parse the SVG
    tree = etree.parse(file_path)
    root = tree.getroot()

    # Namespace handling
    nsmap = {'svg': 'http://www.w3.org/2000/svg'}

    # Find all path elements
    for path in root.findall('.//svg:path', namespaces=nsmap):
        d_value = path.get("d")
        if d_value:
            # Round path data
            rounded_d_value = round_path_d_values(d_value)
            path.set("d", rounded_d_value)

    # Save the modified SVG
    output_file = "rounded_" + file_path
    tree.write(
        output_file, pretty_print=True,
        xml_declaration=True, encoding="utf-8"
    )
    print(f"Rounded SVG saved as {output_file}")


# Use the function with your test SVG
process_svg("test.svg")
