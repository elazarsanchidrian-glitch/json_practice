import json

with open("my_cats.json", "r") as file:
    data = json.load(file)

print(data)
print(type(data))