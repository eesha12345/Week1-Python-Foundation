students = []

def add_student():
    sid = input("Enter ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    student = {
        "id": sid,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    print("Student Added Successfully!")

def view_students():
    if len(students) == 0:
        print("No students found")
        return

    for s in students:
        print(s)

def search_student():
    key = input("Enter ID or Name: ")

    for s in students:
        if s["id"] == key or s["name"].lower() == key.lower():
            print("Found:", s)
            return

    print("Student not found")

def update_student():
    sid = input("Enter ID to update: ")

    for s in students:
        if s["id"] == sid:
            s["name"] = input("New Name: ")
            s["age"] = input("New Age: ")
            s["course"] = input("New Course: ")
            print("Updated Successfully")
            return

    print("Student not found")

def delete_student():
    sid = input("Enter ID to delete: ")

    for s in students:
        if s["id"] == sid:
            students.remove(s)
            print("Deleted Successfully")
            return

    print("Student not found")

while True:
    print("\n--- STUDENT SYSTEM ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")