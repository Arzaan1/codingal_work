student_data = {
    "id1": {"name": "Ali", "class": "7A", "subject": "Math"},
    "id2": {"name": "Ahmed", "class": "7B", "subject": "Science"},
    "id3": {"name": "Ali", "class": "7A", "subject": "Math"},
    "id4": {"name": "Sara", "class": "7C", "subject": "English"}
}

print("Original Student Data:")
print(student_data)

print("\nAccess Student Records:")
print(student_data.get("id1", "Not Found"))
print(student_data.get("id5", "Not Found"))

student_data["id5"] = {
    "name": "John",
    "class": "7D",
    "subject": "Python"
}

print("\nAfter Adding New Student:")
print(student_data)

student_data["id2"]["subject"] = "Computer Science"

print("\nAfter Updating Subject:")
print(student_data)

cleaned_data = {}
seen_records = []

for student_id, details in student_data.items():
    record = (details["name"], details["class"], details["subject"])

    if record not in seen_records:
        cleaned_data[student_id] = details
        seen_records.append(record)

print("\nAfter Removing Duplicates:")
print(cleaned_data)

cleaned_data.pop("id4")

print("\nAfter Removing id4:")
print(cleaned_data)

print("\nTotal Students:", len(cleaned_data))

print("\nFinal Student Records:")
for student_id, details in cleaned_data.items():
    print(student_id, details)