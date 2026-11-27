#Exercise 1: Build the list
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))

#Exercise 2: Index Practice
print(inventory[0])
print(inventory[-1])
print(inventory[len(inventory) // 2])

#Exercise 3: Slicing
print(inventory[:3])
print(inventory[-2:])
print(inventory[::2])

#Exercise 4: Modify
inventory.append("envelope")
print(inventory)
inventory.remove("tape")
print(inventory)
inventory.sort()
print(inventory)

#Exercise 5: Tuple comparison
coords = (40.7128, -74.0060)
try:
    coords[0] = 99
except TypeError as e:
    print("TypeError caught:", e)
    print("Tuples are useful for coordinates because they can't be changed by accident.")
print(coords)

#Exercise 6: Average of a list of sales
sales = [100, 250, 75, 480, 200]
total = sum(sales)
count = len(sales)
print("Total:", total)
print("Count:", count)
print("Average:", total / count)
print("Best:", max(sales))
print("Worst:", min(sales))