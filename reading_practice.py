file = open("students.txt", "r")

students = file.readlines()

for student in students:
    print(student.strip())

file.close()