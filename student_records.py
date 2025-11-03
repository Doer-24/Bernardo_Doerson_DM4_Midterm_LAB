# Description: File handling using pickle and basic file operations

import pickle

# --- Task 4.1: Student Records File System ---

students = [
    {"id": 1, "name": "Alice", "grade": "A"},
    {"id": 2, "name": "Bob", "grade": "B+"},
    {"id": 3, "name": "Charlie", "grade": "A-"}
]

def save_records():
    with open("students.pkl", "wb") as file:
        pickle.dump(students, file)
    print("Student records saved using pickle.")

def load_records():
    try:
        with open("students.pkl", "rb") as file:
            data = pickle.load(file)
            print("Loaded Records:", data)
    except FileNotFoundError:
        print("Error: File not found!")

def export_to_text():
    with open("students.txt", "w") as file:
        for s in students:
            file.write(f"ID: {s['id']}, Name: {s['name']}, Grade: {s['grade']}\n")
    print("Exported student records to students.txt")

save_records()
load_records()
export_to_text()

# --- Task 4.2: File Operations Practice ---
print("\n--- File Operations Practice ---")

try:
    with open("example.txt", "w") as f:
        f.write("This is a new file.\n")
    print("File created and written.")

    with open("example.txt", "a") as f:
        f.write("This line is appended.\n")
    print("File appended.")

    with open("example.txt", "r") as f:
        content = f.read()
        print("File content:\n", content)

except FileNotFoundError:
    print("Error: File not found!")
