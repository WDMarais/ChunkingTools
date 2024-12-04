from lxml import etree
from color_utils import assign_colors_to_ids


def get_namespaced_tag(tag, namespace):
    return f"{{{namespace}}}{tag}"


def handle_inkscape_label(element, namespace):
    label = element.attrib.get(f'{{{namespace}}}label')
    if label:
        element.set('id', label)
        del element.attrib[f'{{{namespace}}}label']


def update_style_to_class(element, ids_to_include, color_map):
    """Update the color of elements based on ids_to_include."""
    label = element.attrib.get('id')

    if label in ids_to_include:
        # Retrieve the color from the color_map
        color = color_map.get(label)
        if color:
            element.attrib['style'] = f"fill:{color};"  # Set color with fill

    # Ensure the existing style is also processed for class assignment
    style = element.attrib.get('style')
    if style:
        styles = style.split(';')
        for s in styles:
            if s.strip().startswith('fill:'):
                color = s.split(':')[1].strip()
                class_name = get_class_for_color(color)
                if class_name:
                    element.attrib['class'] = class_name
                    del element.attrib['style']
                    break


def get_class_for_color(color):
    style_classes = {
        '#e6e6e6': 'district',
        '#cccccc': 'other_country',
    }
    return style_classes.get(color)


def reorder_attributes(element):
    ordered_attributes = {}

    if 'id' in element.attrib:
        ordered_attributes['id'] = element.attrib.pop('id')
    if 'class' in element.attrib:
        ordered_attributes['class'] = element.attrib.pop('class')
    if 'style' in element.attrib:
        ordered_attributes['style'] = element.attrib.pop('style')
    if 'd' in element.attrib:
        ordered_attributes['d'] = element.attrib.pop('d')

    for attr, value in element.attrib.items():
        ordered_attributes[attr] = value

    element.attrib.clear()
    element.attrib.update(ordered_attributes)


def filter_by_ids(element, ids_to_include):
    """
    Filter elements by IDs, keeping only matching elements, their parents, 
    and ensuring <defs> elements are never removed.
    """
    # Preserve <defs> and its contents no matter what
    if element.tag.endswith("defs"):  # Handles namespaced <defs>
        return True

    # Check if this element has an ID that should be kept
    current_id = element.attrib.get('id')
    if current_id in ids_to_include:
        return True

    # Recursively check children
    keep_any_child = False
    for child in list(element):  # Use list to allow safe removal
        if not filter_by_ids(child, ids_to_include):
            element.remove(child)
        else:
            keep_any_child = True

    # Keep this element if any child is kept
    return keep_any_child


def process_svg(input_file, output_file, ids_to_include):
    namespaces = {
        'inkscape': 'http://www.inkscape.org/namespaces/inkscape',
        'xlink': 'http://www.w3.org/1999/xlink',
        'path': 'http://www.w3.org/2000/svg'
    }

    # Generate a color map for the ids
    color_map = assign_colors_to_ids(ids_to_include)

    tree = etree.parse(input_file)
    root = tree.getroot()

    # Step 1: Convert inkscape:label to id
    def assign_ids(element):
        handle_inkscape_label(element, namespaces['inkscape'])
        for child in element:
            assign_ids(child)

    assign_ids(root)

    # Step 2: Filter tree based on IDs
    for child in list(root):  # Use list to avoid modifying during iteration
        filter_by_ids(child, ids_to_include)

    # Step 3: Apply remaining transformations
    def recursive_update(element):
        update_style_to_class(element, ids_to_include, color_map)
        reorder_attributes(element)

        for child in element:
            recursive_update(child)

    recursive_update(root)

    # Save the updated SVG
    tree.write(
        output_file,
        pretty_print=True,
        xml_declaration=True,
        encoding="utf-8"
    )


# Example Usage
input_svg = 'SA_District_Map_Filled.svg'
output_prefix = 'SA_Districts'
configs = [
    {"suffix": "01", "ids_to_include": ['lesotho', 'eswatini', 'mozambique']},
    {"suffix": "02", "ids_to_include": ['botswana', 'eswatini', 'mozambique']},
]

for c in configs:
    output_svg = f"{output_prefix}_{c['suffix']}.svg"
    ids_to_include = c['ids_to_include']
    process_svg(input_svg, output_svg, ids_to_include)
