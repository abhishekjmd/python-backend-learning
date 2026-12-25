import json

developer = [
    {
    "name": "Elon Musk",
    "experience": 2,
    "skills": ["React", "React Native", "Python"]
}, 
    {
    "name": "Mark Zuckerberg",
    "experience": 2,
    "skills": ["React", "React Native", "Python"]
}]

third_developer = {
    "name": "Sam Altman",
    "experience": 1,
    "skills": ["JavaScript", "Node.js", "Python"]
}

with open("developers.json", "r") as file:\
    json_data = json.load(file)

developers = [developer for developer in json_data if developer["name"] != "Elon Musk"]

# for developer in json_data:
#     if developer["name"] == "Elon Musk":
#         developer["experience"] = 8
#         break
#     else:
#         print("developer not found")    



with open("developers.json", "w") as file:
    json.dump(developers, file, indent=2)



# print(json_data)
# print(type(json_data))
print("developers saved successfully")
# print(developers)
# print(type(developers))