with open("students.txt", "w") as file:
    file.write("Dhikrullah Sulaiman\n")
    file.write("Amara Johnson\n")
    file.write("David Smith\n")
    file.write("Sarah Williams\n")
    file.write("Michael Brown\n")

with open("students.txt", "r") as file:
    lines = file.readlines()

for number, line in enumerate(lines, 1):
    print(f"{number}. {line.strip()}")
