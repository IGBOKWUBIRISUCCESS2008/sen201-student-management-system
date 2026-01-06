# List to store students
students = [
    {"id": "001", "name": "John Doe", "course": "Computer Science"},
    {"id": "002", "name": "Mary Smith", "course": "Software Engineering"},
    {"id": "003", "name": "Ahmed Bello", "course": "Information Technology"}
]

def add_student():
    student_id = input("Enter student ID: ")
    name = input("Enter student name: ")
    course = input("Enter course: ")

    student = {
        "id": student_id,
        "name": name,
        "course": course
    }

    students.append(student)
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students available.")
        return

    print("\nList of Students:")
    for student in students:
        print(f"ID: {student['id']}, Name: {student['name']}, Course: {student['course']}")

def main():
    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("Exiting system...")
            break
        else:
            print("Invalid choice")

main()