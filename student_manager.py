
import json
import os

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    sid = input("Enter Student ID: ")

    if any(s["id"] == sid for s in students):
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    marks = float(input("Enter Marks: "))

    student = {
        "id": sid,
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)
    save_students(students)
    print("Student added successfully!")


def display_students(students):
    if not students:
        print("No student records found.")
        return

    for student in students:
        print(student)


def search_student(students):
    sid = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == sid:
            print("Student Found:", student)
            return

    print("Student not found.")


def update_student(students):
    sid = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == sid:
            student["name"] = input("Enter New Name: ")
            student["age"] = int(input("Enter New Age: "))
            student["marks"] = float(input("Enter New Marks: "))

            save_students(students)
            print("Student updated successfully!")
            return

    print("Student not found.")


def delete_student(students):
    sid = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == sid:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully!")
            return

    print("Student not found.")


def show_topper(students):
    if not students:
        print("No records available.")
        return

    topper = max(students, key=lambda s: s["marks"])
    print("Class Topper:", topper)


def show_average(students):
    if not students:
        print("No records available.")
        return

    average = sum(s["marks"] for s in students) / len(students)
    print("Average Marks:", round(average, 2))


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Show Average Marks")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            show_topper(students)
        elif choice == "7":
            show_average(students)
        elif choice == "8":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
