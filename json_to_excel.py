import json
import csv

# Load JSON
with open("output.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Write CSV
with open("output.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["id", "voter_id", "name", "age", "gender", "father_mother"]
    )
    writer.writeheader()
    writer.writerows(data)

print("CSV file created: output.csv")