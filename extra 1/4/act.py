books = ["Harry Potter", "Matilda", "Diary of a Wimpy Kid", "The Hobbit"]
copies = [3, 2, 0, 4]

library = {book: count for book, count in zip(books, copies)}

print("Library:", library)

available = [book for book in books if library[book] > 0]
print("Available books:", available)

choice = input("Which book do you want to borrow? ")

if choice not in library or library[choice] == 0:
    print("Sorry, this book is not available")
    exit()

fees = [2, 3, 4, 5]

extra = int(input("Enter extra late fee: "))

new_fees = list(map(lambda x: x + extra, fees))

index = books.index(choice)

print("Book index:", index)
print("Updated late fee:", new_fees[index])

library[choice] = library[choice] - 1

print("")
print("===== LIBRARY SUMMARY =====")
print("Borrowed book:", choice)
print("Remaining copies:", library[choice])
print("Late fees:", new_fees)
print("Updated library:", library)
print("===========================")