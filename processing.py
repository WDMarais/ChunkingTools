import json
import os
from collections import OrderedDict

# Use the current directory as the base directory
base_dir = os.path.expanduser(".")
fn = "EasternAfrica_North_Connections.json"
file_path = os.path.join(base_dir, "resources", "svg", fn)

# Check if the file exists before attempting to load it
if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
else:
    # Load the adjacency list from the JSON file
    with open(file_path, "r") as file:
        adjacency = json.load(file)

    # Ensure bidirectional connections and sort neighbors alphabetically
    for key, neighbors in list(adjacency.items()):
        for neighbor in neighbors:
            # Ensure that 'key' is in the adjacency list of 'neighbor'
            if neighbor not in adjacency:
                adjacency[neighbor] = []
            if key not in adjacency[neighbor]:
                adjacency[neighbor].append(key)

    # Sort each list of neighbors alphabetically
    for key in adjacency:
        adjacency[key] = sorted(adjacency[key])

    # Sort the entire dictionary by keys
    sorted_adjacency = OrderedDict(sorted(adjacency.items()))

    # Save the updated and sorted adjacency list back to the JSON file
    with open(file_path, "w") as file:
        json.dump(sorted_adjacency, file, indent=4)

    print("Sorted Bidirectional adjacency list saved successfully.")
