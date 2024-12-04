import json

# Load the data from the Africa.json file
with open('Africa.json', 'r') as infile:
    data = json.load(infile)

# Initialize a dictionary to hold the new region titles
region_titles = {}

# Process each item in the data
for item in data:
    for region in item["regions"]:
        # Convert the region to title case, replacing underscores with spaces
        region_title = region.replace('_', ' ').title()
        # Add the region to the new dictionary with the title-case value
        region_titles[region] = region_title

# Sort the dictionary by key (alphabetically)
sorted_region_titles = dict(sorted(region_titles.items()))

# Save the new dictionary as a JSON file
with open('Africa_en.json', 'w') as outfile:
    json.dump(sorted_region_titles, outfile, indent=4)

print("Africa_en.json has been created.")
