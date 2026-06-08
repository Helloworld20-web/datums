mi_name = {"name": "Mimi","name2": "Mimoring" ,"name3": "Mi", "name4": "Migin", "name5":"Ignmi","name6":"Hemi"}

print(mi_name.get("name3"))
print(mi_name.get("Mimi"))

mi_name.pop("name5")
print(mi_name.get("name5"))

mi_name["name6"] = "Meredmi"

mi_name["name3"] = "Mipork"

print(mi_name.keys())
print(mi_name.values())