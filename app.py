""" users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "admin"},
    {"name": "David"},
    {"name": "Eve", "role": "moderator"}
]

for user in users:
    try:
        if user["role"] == "admin":
            print(user)
    except KeyError:
        continue """


import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)
print(data[0])

# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.
# Add a language choice feature and print the pokemons name based on the user input
# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user
#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 
#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!

def pokemon_names(language="english"):
    if language not in ("english", "japanese", "chinese", "french"):
        print("Invalid language. Using English.")
        language = "english"

    for pokemon in data:
        print(pokemon["name"][language])


pokemon_names(input("Choose a language (english, japanese, chinese, french): ").lower())

search = input("Search for a Pokemon name: ").lower()
found = False

for pokemon in data:
    name = pokemon["name"]["english"]
    if search in name.lower():
        print(name)
        found = True 

if not found:
    print("No Pokemon found.")

