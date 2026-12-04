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


