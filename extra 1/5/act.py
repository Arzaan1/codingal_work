import array

box1 = {"Chips", "Cookies", "Juice"}
box2 = {"Banana", "Cookies", "Chips"}

print("Snack Box 1:", box1)
print("Snack Box 2:", box2)

box1.add("Banana")
print("Updated Box 1:", box1)

common = box1.intersection(box2)
print("Common snacks:", common)

snack_counts = array.array('i', [2, 3, 5, 4])

snack_counts.insert(0, 1)
snack_counts.append(6)

print("Snack counts:", snack_counts)

print("Number of 3s:", snack_counts.count(3))

snack_counts.reverse()
print("Reversed counts:", snack_counts)

print("")
print("===== SNACK BOX SUMMARY =====")
print("Box 1:", box1)
print("Box 2:", box2)
print("Shared snacks:", common)
print("Final counts:", snack_counts)
print("=============================")