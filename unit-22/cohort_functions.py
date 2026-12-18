def get_grade(score):
    if score >= 70:
        return "A"
    if score >= 60:
        return "B"
    if score >= 50:
        return "C"
    if score >= 40:
        return "D"
    return "F"


def get_remark(grade):
    if grade == "A":
        return "Excellent"
    if grade == "B":
        return "Very Good"
    if grade == "C":
        return "Good"
    if grade == "D":
        return "Pass"
    return "Needs Improvement"


def print_result(student):
    grade = get_grade(student["score"])
    remark = get_remark(grade)

    print(f"Name: {student['name']}")
    print(f"Score: {student['score']}")
    print(f"Grade: {grade}")
    print(f"Remark: {remark}")
    print("-" * 30)


students = [
    {"name": "Dhikrullah", "score": 85},
    {"name": "Amara", "score": 72},
    {"name": "David", "score": 56},
    {"name": "Sarah", "score": 38}
]

for student in students:
    print_result(student)
