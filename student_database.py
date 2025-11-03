# Description: Student database using dictionaries and word frequency counter

from collections import Counter

# --- Task 3.1: Student Database ---
students = {}

def add_student(student_id, name, grade, major):
    students[student_id] = {'name': name, 'grade': grade, 'major': major}
    print(f"Added student {name} (ID: {student_id})")

def get_student(student_id):
    return students.get(student_id, "Student not found")

def update_grade(student_id, new_grade):
    if student_id in students:
        students[student_id]['grade'] = new_grade
        print(f"Updated grade for {students[student_id]['name']} to {new_grade}")
    else:
        print("Student not found")

def display_all():
    print("\nAll Students:")
    for sid, info in students.items():
        print(f"ID: {sid}, Name: {info['name']}, Grade: {info['grade']}, Major: {info['major']}")

# Test Data
add_student(101, "Alice", "A", "Computer Science")
add_student(102, "Bob", "B+", "Information Technology")
add_student(103, "Charlie", "A-", "Software Engineering")

display_all()
update_grade(102, "A")
print(get_student(101))

# --- Task 3.2: Word Frequency Counter ---
print("\n--- Word Frequency Counter ---")

text = "Python programming is fun. Python makes automation easy. Learning Python improves logic."
words = text.lower().replace('.', '').split()
word_count = Counter(words)

print("Word Frequencies:")
for word, freq in word_count.most_common():
    print(f"{word}: {freq}")

most_common = word_count.most_common(1)[0]
print(f"\nMost common word: {most_common[0]} ({most_common[1]} times)")

#D☼