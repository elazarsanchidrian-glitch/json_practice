import json

with open("my_cats.json", "r") as file:
    data = json.load(file)

print(data)
print(type(data))
print(len(data["cats"]))

for cat in data["cats"]:
    print(cat["name"])