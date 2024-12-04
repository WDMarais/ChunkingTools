from bs4 import BeautifulSoup
import pandas as pd

# Step 1: Send a GET request to the webpage
file_path = "KangxiRadicals.html"

# Open and read the file
with open(file_path, "r", encoding="utf-8") as file:
    html_content = file.read()

# Step 2: Parse the HTML content with BeautifulSoup
soup = BeautifulSoup(html_content, "html5lib")

# Step 3: Find the specific table
# Locate the table by class or other identifying attributes

tables = soup.find_all("table", class_="wikitable")
table = tables[1]
print("\n".join(table.prettify().splitlines()[:50]))
# Step 4: Extract table headers
headers = []
thead = table.find("thead")
for th in thead.find_all("th"):
    headers.append(th.get_text(strip=True))

# Step 5: Extract rows and cells
rows = []
for tr in table.find("tbody").find_all("tr"):
    cells = tr.find_all(["td", "th"])
    row = [cell.get_text(strip=True) for cell in cells]
    if row:  # Only add non-empty rows
        rows.append(row)

# Step 6: Convert to DataFrame
df = pd.DataFrame(rows, columns=headers)

# Step 7: Display the DataFrame (optional)
print(df)

# Step 8: Save to CSV or process further
df.to_csv("radical_table.csv", index=False)
