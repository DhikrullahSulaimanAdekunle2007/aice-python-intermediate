import os

filename = "records.txt"

with open(filename, "w") as file:
    file.write("Dhikrullah Sulaiman\n")
    file.write("Amara Johnson\n")
    file.write("David Smith\n")

with open(filename, "a") as file:
    file.write("Sarah Williams\n")
    file.write("Michael Brown\n")

if os.path.exists(filename):
    with open(filename, "r") as file:
        for line in file:
            print(line.strip())
else:
    print("File does not exist.")

