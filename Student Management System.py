students = []

def add_student(students):
    student_name = input("Enter the student name: ")

    with open("students.txt", "a") as file:
        file.write(student_name + "\n")

    print("Student added successfully!")

def view_students(students):
    with open("students.txt", "r") as file:
        student_list = file.readlines()

    if not student_list:
        print("No student found!")

    else:
        print("List of students:")

        for student in student_list:
            print(student.strip())

def search_student(students):
    search = input("Enter student name to search: ")

    with open("students.txt", "r") as file:
        student_list = file.readlines()

    student_list = [student.strip() for student in student_list]

    if search in student_list:
        print(f"{search} is found in the student list.")

    else:
        print(f"{search} is not found in the student list.")

def delete_student(students):
    delete_name = input("Enter student name to delete: ")

    with open("students.txt", "r") as file:
        student_list = file.readlines()

    student_list = [student.strip() for student in student_list]

    if delete_name in student_list:
        student_list.remove(delete_name)

        with open("students.txt", "w") as file:
            for student in student_list:
                file.write(student + "\n")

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