from bs4 import BeautifulSoup
import json

# Read HTML from file
with open("nirbachan.txt", "r", encoding="utf-8") as file:
    html = file.read()

soup = BeautifulSoup(html, "html.parser")

rows = soup.find_all("tr")

data = []

for row in rows:
    cols = row.find_all("td")

    if len(cols) >= 7:
        record = {
            "id": int(cols[0].get_text(strip=True)),
            "voter_id": cols[1].get_text(strip=True),
            "name": cols[2].get_text(strip=True),
            "age": int(cols[3].get_text(strip=True)),
            "gender": cols[4].get_text(strip=True),
            "father_mother": cols[6].get_text(strip=True)
        }

        data.append(record)

# Print clean JSON format
print(json.dumps(data, ensure_ascii=False, indent=2))

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)