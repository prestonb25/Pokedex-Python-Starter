import json

with open("Jikan.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]   # a list of 25 anime (each one is a dictionary)


# ------------------------------------------------------------
# Q1. Filtering and counting
# Print the title and score of every anime with a score
# greater than 9.0. Then print how many there were.
# ------------------------------------------------------------

count = 0
for anime in anime_list:
    score = anime.get("score")
    if score is not None and score > 9.0:
        print(anime["title"], score)
        count += 1

print("Number of anime:", count)



# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average score of all the anime
# in the list. Round the answer to 2 decimal places.
# ------------------------------------------------------------

import json

with open("Jikan.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]

total = 0
for anime in anime_list:
    total += anime["score"]

average = total / len(anime_list)
print(round(average, 2))


# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title and episode count of the anime that has the
# most episodes.
# Hint: look closely at the "episodes" values. Does every
# anime have a number?
# ------------------------------------------------------------

max_episodes = 0
max_title = ""

for anime in anime_list:
  if anime["episodes"] is not None:
    if anime["episodes"] > max_episodes:
      max_episodes = anime["episodes"]
      max_title = anime["title"]

print(max_title, max_episodes)


# ------------------------------------------------------------
# Q4. Nested lists
# Each anime has a "genres" list. Each item in that list is a
# dictionary with a "name" key (for example, "Comedy").
# Print the title of every anime that has the genre "Comedy".
# ------------------------------------------------------------

for anime in anime_list:
        for genre in anime["genres"]:
            if genre=="comedy"
            print(anime["title"])
            break 
