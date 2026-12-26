source_file = "students.txt"
output_file = "student_report.txt"

with open(source_file, "w") as file:
    file.write("  Dhikrullah Sulaiman  \n")
    file.write("Amara Johnson\n")
    file.write("  David Smith  \n")
    file.write("\n")
    file.write("Sarah Williams\n")
    file.write("Michael Brown\n")

with open(source_file, "r") as file:
    raw_names = file.readlines()

processed_names = []

for name in raw_names:
    clean_name = name.strip()
    if clean_name:
        processed_names.append(clean_name.title())

with open(output_file, "w") as file:
    file.write("SULIX STUDENT REPORT\n")
    file.write("=" * 30 + "\n")

    for number, name in enumerate(processed_names, 1):
        file.write(f"{number}. {name}\n")

    file.write("=" * 30 + "\n")
    file.write(f"Total students: {len(processed_names)}\n")

with open(output_file, "r") as file:
    print(file.read())
