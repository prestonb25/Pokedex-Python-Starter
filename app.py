import json

pokedex = open("./pokedex.json", encoding="utf8")
data = json.load(pokedex)
print(data[0])

moves_file = open("./moves.json", encoding="utf8")
moves = json.load(moves_file)


def print_all_names():
    for pokemon in data:
        print(pokemon["name"]["english"])


def print_names_in_language():
    language = input("Choose a language (english, japanese, chinese, french): ").lower()
    if language not in data[0]["name"]:
        print("That language is not available.")
        return
    for pokemon in data:
        print(pokemon["name"][language])


def find_by_type(type_name):
    results = []
    for pokemon in data:
        if type_name.lower() in [t.lower() for t in pokemon["type"]]:
            results.append(pokemon)
    if len(results) == 0:
        print("No pokemon found with the type", type_name)
    return results


def find_by_name(search):
    results = []
    for pokemon in data:
        if search.lower() in pokemon["name"]["english"].lower():
            results.append(pokemon)
    if len(results) == 0:
        print("No pokemon found matching", search)
    return results


def show_moves_for_pokemon(pokemon_name):
    matches = find_by_name(pokemon_name)
    if len(matches) == 0:
        return
    pokemon = matches[0]
    print(pokemon["name"]["english"], "is", "/".join(pokemon["type"]))
    for move in moves:
        if move["type"] in pokemon["type"]:
            print(move["type"], "-", move["ename"])


while True:
    print("\n1. Print all names")
    print("2. Print names in a language")
    print("3. Search by type")
    print("4. Search by name")
    print("5. Show moves for a pokemon")
    print("6. Quit")
    choice = input("Pick an option: ")

    if choice == "1":
        print_all_names()
    elif choice == "2":
        print_names_in_language()
    elif choice == "3":
        found = find_by_type(input("Type: "))
        for p in found:
            print(p["name"]["english"])
    elif choice == "4":
        found = find_by_name(input("Name: "))
        for p in found:
            print(p["name"]["english"])
    elif choice == "5":
        show_moves_for_pokemon(input("Pokemon name: "))
    elif choice == "6":
        break
    else:
        print("Invalid choice.")

