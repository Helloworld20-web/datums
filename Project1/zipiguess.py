name = ["name1","name2","name3","name4","name5","name6"]
mi = ["Mimi","Mimoring","Mi","Migin","Ignmi","Hemi"]

mi_name = dict(zip(name, mi))

print(mi_name.get("name3"))
print(mi_name.get("Mimi"))

mi_name.pop("name5")
print(mi_name.get("name5"))

mi_name["name6"] = "Meredmi"

mi_name["name3"] = "Mipork"

print(mi_name.keys())
print(mi_name.values())