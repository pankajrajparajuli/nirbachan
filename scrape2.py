from bs4 import BeautifulSoup
import json

# Read txt from file
with open("cards.txt", "r", encoding="utf-8") as file:
    html = file.read()

soup = BeautifulSoup(html, "html.parser")

cards = soup.find_all("a", class_="player_card_link")

data = []

for card in cards:
    try:
        name = card.find("div", class_="player_cards__card_name").get_text(strip=True)

        level_text = card.find("div", class_="player_cards__card_level").get_text(strip=True)
        level = int(level_text.replace("Lvl ", ""))

        elixir = int(card.find("div", class_="player_cards__crelixir").get_text(strip=True))

        progress_text = card.find("div", class_="card_upgrades").get_text(strip=True)
        current, total = map(int, progress_text.split("/"))

        record = {
            "name": name,
            "level": level,
            "elixir": elixir,
            "progress_current": current,
            "progress_total": total
        }

        data.append(record)

    except Exception as e:
        print("Error parsing card:", e)

# Print JSON
print(json.dumps(data, indent=2))

# Save to file
with open("cards_output.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)