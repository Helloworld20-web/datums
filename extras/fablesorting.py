fables = ["The Fox & the Grapes", "Mi", "The Lion & the Mouse", "The Hare & the Tortoise", "The Goose & the Golden Egg"]

print(f"Removing one: {fables.pop(1)}")

print(f"Adding another fable: {fables.append("The Goatherd & the Wild Goats")}")

print(f"First fable: {fables[0]}")

print(f"Last fable: {fables[-1]}")

print(f"Reversing the fables: {fables.reverse()}")

fable_num = {1, 2, 3, 4, 5}

fabled = dict(zip(fables, fable_num))

print(f"\nAll fables with chapters: {fabled}")

fabinput = int(input("\nPlease enter number: "))

fable_chap = False

for numed, fable in zip(fable_num, fables):
    if fabinput == numed:
        print(f"You selected: {fable}")
        fable_chap = True

if fable_chap == False:
    print("No fables here :(")
