import json

with open ("emel_gira_stations_january_2019.json", 'r', encoding="utf-8") as file:
    data = json.load(file)

print(json.dumps(data[:2] if isinstance(data,list) else data, indent=2)[:2000])