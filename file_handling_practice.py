file = open("students.txt", "w")

file.write("Rahul\n")
file.write("Aman\n")
file.write("Priya\n")

file.close()


file = open("students.txt", "r")

data = file.read()

print(data)

file.close()