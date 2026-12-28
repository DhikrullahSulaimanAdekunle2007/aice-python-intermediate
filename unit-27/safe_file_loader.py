def load_student_data(filename):
    try:
        with open(filename, "r") as file:
            content = file.readlines()
    except FileNotFoundError:
        print(f"Error: '{filename}' does not exist.")
        return []
    else:
        students = [line.strip() for line in content if line.strip()]
        print(f"Successfully loaded {len(students)} student(s).")
        for student in students:
            print(student)
        return students


load_student_data("students.txt")
