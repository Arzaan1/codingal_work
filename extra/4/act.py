
habit_info = ("Reading", True, 7, 30)

weekly_habits = (1, 1, 0, 1, 0, 1, 1)

print("Habit name", habit_info[0])
print("Active", habit_info[1])
print("Total days", habit_info[2])
print("Average time", habit_info[3])

print("Weekly habits", weekly_habits)

print("Number of days", len(weekly_habits))

print("Monday", weekly_habits[0])
print("Thursday", weekly_habits[3])

print("First three days", weekly_habits[0:3])
print("Last two days", weekly_habits[5:7])

new_week = weekly_habits + (1,)

print("Updated week", new_week)

completed = weekly_habits.count(1)
missed = weekly_habits.count(0)

for day in weekly_habits:
    if day == 1:
        print("Habit completed")
    else:
        print("Habit missed")

print("Completed days", completed)
print("Missed days", missed)

print("Weekly Habit Tracker Summary")
print("Habit", habit_info[0])
print("Days tracked", len(weekly_habits))
print("Completed", completed)
print("Missed", missed)

if completed > missed:
    print("Great progress keep going")
else:
    print("Keep trying next week")
