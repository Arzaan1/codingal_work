grades = {
    "Alice": 88,
    "Bob": 73,
    "Charlie": 95,
    "David": 90,
    "Emma": 94
}

total = 0

for name in grades:
    total = total + grades[name]

average = total / len(grades)

print("Class average:", average)

top_score = 0
top_name = ""

for name in grades:
    if grades[name] > top_score:
        top_score = grades[name]
        top_name = name

print("Highest score:", top_name, top_score)

student = input("Look up a student: ")

score = grades.get(student, "Not found")

print("Score:", score)