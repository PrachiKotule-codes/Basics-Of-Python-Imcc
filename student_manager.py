
import json
import os

FILE_NAME = "students.json"


# Load student records from JSON file
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    return []


# Save student records
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Get valid integer input
def get_age():
    while True:
        try:
            age = int(input("Enter Age: "))
            if age > 0:
                return age
            print("Age must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")


# Get valid marks
def get_marks():
    while True:
        try:
            marks = float(input("Enter Marks: "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter valid marks.")


# Add a new student
def add_student(students):
    sid = input("Enter Student ID: ")

    for student in students:
        if student["id"] == sid:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ")
    age = get_age()
    marks = get_marks()

    student = {
        "id": sid,
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


# Display all students
def display_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n----- STUDENT RECORDS -----")

    for student in students:
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Marks:", student["marks"])
        print("---------------------------")


# Search student by ID
def search_student(students):
    sid = input("Enter Student ID: ")

    for student in students:
        if student["id"] == sid:
            print("\nStudent Found!")
            print(student)
            return

    print("Student not found.")


# Update student details
def update_student(students):
    sid = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == sid:
            student["name"] = input("Enter New Name: ")
            student["age"] = get_age()
            student["marks"] = get_marks()

            save_students(students)
            print("Student updated successfully!")
            return

    print("Student not found.")


# Delete a student
def delete_student(students):
    sid = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == sid:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully!")
            return

    print("Student not found.")


# Display student with highest marks
def show_topper(students):
    if not students:
        print("No records available.")
        return

    topper = max(students, key=lambda s: s["marks"])

    print("\n----- CLASS TOPPER -----")
    print("Name:", topper["name"])
    print("Marks:", topper["marks"])


# Calculate average marks
def show_average(students):
    if not students:
        print("No records available.")
        return

    total = sum(student["marks"] for student in students)
    average = total / len(students)

    print("Average Marks:", round(average, 2))


# Main menu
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

        choice = input("\nEnter your choice: ")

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
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# Start the program
if __name__ == "__main__":
    main()
