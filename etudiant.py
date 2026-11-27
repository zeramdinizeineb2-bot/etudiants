
students = []
def add_student():
    print("\n--- ADD STUDENT ---")
    student = {}
    student["id"] = input("Enter student ID: ")
    for s in students:
        if s["id"] == student["id"]:
            print("Error: This ID already exists!")
            return

    student["name"] = input("Enter student name: ")
    student["age"] = int(input("Enter student age: "))

    student["notes"] = []

    n = int(input("How many grades? "))

    for i in range(n):
        note = float(input("Enter grade: "))
        student["notes"].append(note)

    students.append(student)
    print("Student added successfully!")

def display_students():
    print("\n--- STUDENT LIST ---")
    if len(students) == 0:
        print("No students found.")
        return

    for s in students:
        print("\nID:", s["id"])
        print("Name:", s["name"])
        print("Age:", s["age"])
        print("Grades:", s["notes"])

        if len(s["notes"]) > 0:
            average = sum(s["notes"]) / len(s["notes"])
            print("Average:", round(average, 2))
        else:
            print("Average: No grades available")

def search_student():
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter student ID: ")

    for s in students:
        if s["id"] == student_id:
            print("Student found!")
            print("ID:", s["id"])
            print("Name:", s["name"])
            print("Age:", s["age"])
            print("Grades:", s["notes"])
            return

    print("Student not found.")
def update_student():
    print("\n--- UPDATE STUDENT ---")
    student_id = input("Enter student ID: ")
    for s in students:
        if s["id"] == student_id:

            print("1. Update name")
            print("2. Update age")
            print("3. Update grades")

            choice = input("Enter your choice: ")

            if choice == "1":
                s["name"] = input("Enter new name: ")

            elif choice == "2":
                s["age"] = int(input("Enter new age: "))

            elif choice == "3":
                s["notes"] = []

                n = int(input("How many grades? "))

                for i in range(n):
                    note = float(input("Enter new grade: "))
                    s["notes"].append(note)

            else:
                print("Invalid choice!")
                return

            print("Student updated successfully!")
            return

    print("Student not found.")
def delete_student():
    print("\n--- DELETE STUDENT ---")
    student_id = input("Enter student ID: ")
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            print("Student deleted successfully!")
            return

    print("Student not found.")
def calculate_average():
    print("\n--- CALCULATE AVERAGE ---")
    student_id = input("Enter student ID: ")
    for s in students:
        if s["id"] == student_id:

            if len(s["notes"]) == 0:
                print("No grades available.")
                return

            average = sum(s["notes"]) / len(s["notes"])

            print("Student:", s["name"])
            print("Average:", round(average, 2))
            return

    print("Student not found.")
while True:
    print("\n================================")
    print("     STUDENT MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average")
    print("7. Exit")
    print("================================")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        calculate_average()
    elif choice == "7":
        print("Thank you for using Student Management System!")
        break
    else:
        print("Invalid choice! Please try again.")
