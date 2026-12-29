students = []

def add_student(students):
        student_name = input("Enter the student name: ")
        students.append(student_name)
        print("Student added successfully!")

def view_students(students):
        if not students:
            print("No student found")
        else:
            print("List of students:")
            for student in students:
                print(student)

def search_student(students):
        if not students:
                    print("No student found")
                    return
        
        search = input("Enter student name to search:")
        if search in students:
            print(f"{search} is found in the student list.")
        else:
            print(f"{search} is not found in the student list.")

def delete_student(students):
        if not students:
                    print("No student found")
                    return

        delete_name = input("Enter student name to delete:")
        if delete_name in students:
            students.remove(delete_name)
            print("Student deleted successfully!")
        else:
                    print("Student not found!")

while True:

    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student(students)

    elif choice == 2:
        view_students(students)

    elif choice == 3:
        search_student(students)

    elif choice == 4:
        delete_student(students)

    elif choice == 5:
        print("Exiting the program")
        break

    else:
        print("Invalid choice")