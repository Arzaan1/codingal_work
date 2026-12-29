habit = ("Reading", True, 7, 20.5)#For this line i used google help because i was stuck on this part of code

days = (1, 0, 1, 1, 0, 1, 1)

print("Habit:", habit)
print("Weekly record:", days)

total = len(days)
print("Total days:", total)

print("Day 1:", days[0])
print("Day 4:", days[3])

print("First three:", days[:3])
print("Weekend:", days[-2:])

new_days = days + (1,)
print("Updated record:", new_days)

done = new_days.count(1)
missed = new_days.count(0)

print("Completed:", done)
print("Missed:", missed)

good = 0
bad = 0

for day in new_days:
    if day == 1:
        good = good + 1
    else:
        bad = bad + 1

print("")

if good > bad:
    print("Great habit progress!")
else:
    print("Try to be more consistent!")

print("===== HABIT SUMMARY =====")
print("Habit name:", habit[0])
print("Weekly record:", new_days)
print("Completed days:", good)
print("Missed days:", bad)
print("=========================")