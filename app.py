import argparse
import json
from pathlib import Path

folder = Path(__file__).parent

with (folder / "pokedex.json").open(encoding="utf8") as file:
    data = json.load(file)

try:
    with (folder / "moves.json").open(encoding="utf8") as file:
        moves = json.load(file)
except FileNotFoundError:
    moves = []

if isinstance(moves, dict):
    moves = moves.get("moves", [])

if isinstance(data, list):
    pokemon = data
elif isinstance(data, dict):
    pokemon = data.get("pokemon") or data.get("pokedex") or data.get("data") or data
else:
    pokemon = []


def name(item):
    if isinstance(item, dict):
        return str(item.get("name", item.get("Name", "Unknown")))
    return str(item)


def print_item(item):
    if isinstance(item, dict):
        for key, value in item.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
    else:
        print(item)


import sys

if len(sys.argv) > 1:
    command = sys.argv[1].lower()
else:
    command = None

if command == "list":
    limit = None
    if len(sys.argv) > 2:
        try:
            limit = int(sys.argv[2])
        except ValueError:
            pass
    entries = pokemon[:max(0, limit)] if limit is not None else pokemon
    for i, item in enumerate(entries, 1):
        print(f"{item.get('id', i) if isinstance(item, dict) else i:>4}  {name(item)}")

elif command in ("search", "show"):
    query = " ".join(sys.argv[2:]).lower()
    matches = [
        item for item in pokemon
        if query in name(item).lower()
        or isinstance(item, dict) and query in str(item.get("id", "")).lower()
    ]

    for i, item in enumerate(matches, 1):
        if command == "show":
            print_item(item)
        else:
            print(name(item))

elif command == "moves":
    query = " ".join(sys.argv[2:]).lower()
    matches = [
        move for move in moves
        if query in (move.lower() if isinstance(move, str) else json.dumps(move).lower())
    ] if isinstance(moves, list) else []

    for move in matches:
        print_item(move)

else:
    print("Usage:")
    print("  app.py list [limit]")
    print("  app.py search <query>")
    print("  app.py show <query>")
    print("  app.py moves <query>")
