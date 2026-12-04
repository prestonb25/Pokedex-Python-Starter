import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def load_json_list(filename, key=None):
    """Load a JSON array from the project directory."""
    with (BASE_DIR / filename).open(encoding="utf8") as f:
        value = json.load(f)
    if isinstance(value, dict) and key:
        value = value.get(key)
    if not isinstance(value, list):
        raise ValueError(f"{filename} must contain a JSON array")
    return value


data = load_json_list("pokedex.json")

try:
    # The supplied move dataset is a JSON array; also accept {"moves": [...]}.
    moves = load_json_list("moves.json", "moves")
except FileNotFoundError:
    moves = []


def name(p):
    n = p.get("name", "Unknown")
    if isinstance(n, dict):
        return n.get("english", "Unknown")
    return n


def pokemon_names(language="english"):
    for p in data:
        n = p.get("name", {})
        print(n.get(language, n.get("english", "Unknown")) if isinstance(n, dict) else n)


def pokemon_by_type(type_name):
    found = [p for p in data if type_name.lower() in [t.lower() for t in p.get("type", [])]]
    if not found:
        print("No Pokemon found.")
        return []
    for p in found:
        print(name(p))
    return found


def find_pokemon(search):
    found = [p for p in data if search.lower().strip() in name(p).lower()] if search.strip() else []
    if not found:
        print("No Pokemon found.")
        return []
    for p in found:
        print(name(p))
    return found


def show_moves_for_pokemon(pokemon_name):
    query = pokemon_name.casefold().strip()
    p = next((p for p in data if str(name(p)).casefold() == query), None)
    if not p:
        print("No Pokemon found.")
        return

    pokemon_types = p.get("type", [])
    if isinstance(pokemon_types, str):
        pokemon_types = [pokemon_types]
    types = {str(t).casefold() for t in pokemon_types}
    found = [
        m for m in moves
        if isinstance(m, dict) and str(m.get("type", "")).casefold() in types
    ]

    if not found:
        print("No moves found.")
        return

    print("Moves:")
    for m in found:
        move_name = m.get("ename") or m.get("name") or "Unknown move"
        power = m.get("power") if m.get("power") is not None else "—"
        accuracy = m.get("accuracy") if m.get("accuracy") is not None else "—"
        pp = m.get("pp") if m.get("pp") is not None else "—"
        print(f"{move_name} | Type: {m.get('type', 'Unknown')} | Power: {power} | Accuracy: {accuracy} | PP: {pp}")


if __name__ == "__main__":
    language = input("Language: ").strip().lower()
    pokemon_names(language)

    t = input("Type: ").strip()
    if t:
        pokemon_by_type(t)

    find_pokemon(input("Name: "))

    p = input("Moves for: ").strip()
    if p:
        show_moves_for_pokemon(p)

