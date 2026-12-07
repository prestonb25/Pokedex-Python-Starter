import json

with open("Jikan.json", "r", encoding="utf-8") as f:
    data = json.load(f)
anime_list = data["data"]   # a list of 25 anime (each one is a dictionary)


# # ------------------------------------------------------------
# # Q1. Filtering and counting
# # Print the title and score of every anime with a score
# # greater than 9.0. Then print how many there were.
# # ------------------------------------------------------------

count = 0
 
for anime in anime_list:
    if anime["score"] > 9:
            print(anime["title"], anime["score"])
count += 1
 
print(count)



# # ------------------------------------------------------------
# # Q2. Accumulator
# # Calculate and print the average score of all the anime
# # in the list. Round the answer to 2 decimal places.
# # ------------------------------------------------------------
total = 0
 
for anime in anime_list:
    total += anime["score"]
 
average = total / len(anime_list)
 
print(round(average, 2))



# # ------------------------------------------------------------
# # Q3. Finding the maximum
# # Print the title and episode count of the anime that has the
# # most episodes.
# # Hint: look closely at the "episodes" values. Does every
# # anime have a number?
# # ------------------------------------------------------------

longest = anime_list[0]
 
for anime in anime_list:
    if anime["episodes"] and anime["episodes"] > longest["episodes"]:
        longest = anime
 
print(longest["title"], longest["episodes"])



# # ------------------------------------------------------------
# # Q4. Nested lists
# # Each anime has a "genres" list. Each item in that list is a
# # dictionary with a "name" key (for example, "Comedy").
# # Print the title of every anime that has the genre "Comedy".
# # ------------------------------------------------------------

for anime in anime_list:
    for genre in anime["genres"]:
        if genre["name"] == "Comedy":
            print(anime["title"])
    break





