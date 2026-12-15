
marks = []

marks = [85, 90, 76, 95, 80]
print("Student marks", marks)

sample = [70, 80, 90] * 2
print("Sample list", sample)

print("Number of marks", len(marks))

print("First mark", marks[0])
print("Last mark", marks[-1])

print("First three marks", marks[0:3])
print("Reversed marks", marks[::-1])

def check_marks():
    for mark in marks:
        if str(mark)[0] == str(mark)[-1]:
            print(mark, "First and last digit match")
        else:
            print(mark, "Digits do not match")

check_marks()

total = 0

for mark in marks:
    total = total + mark

average = total / len(marks)

marks.sort()

print("Total marks", total)
print("Average marks", average)
print("Smallest mark", marks[0])
print("Largest mark", marks[-1])

print("Student Marks List Analyzer Complete")
