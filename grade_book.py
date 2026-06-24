
grade_book = {
    "Alice": 88,
    "Bob": 75,
    "Charlie": 92,
    "Diana": 65,
    "Evan": 81
}

print("--- Student Grade Book Summary ---")


total_score = 0
for student, score in grade_book.items():
    total_score += score

class_average = total_score / len(grade_book)
print(f"Class Average: {class_average:.2f}")


top_student = max(grade_book, key=grade_book.get)
bottom_student = min(grade_book, key=grade_book.get)

print(f"Top Scorer: {top_student} ({grade_book[top_student]})")
print(f"Bottom Scorer: {bottom_student} ({grade_book[bottom_student]})")

print("-" * 34)


search_name = input("Enter a student's name to look up their grade: ").strip()


result = grade_book.get(search_name, "Not Found")

if result != "Not Found":
    print(f"✨ {search_name}'s score is: {result}")
else:
    print(f" Sorry, '{search_name}' is not registered in this grade book.")
