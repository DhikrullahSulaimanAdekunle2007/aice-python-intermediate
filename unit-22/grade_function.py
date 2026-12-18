def get_grade(score):
    if score < 0 or score > 100:
        return "Invalid score"

    if score >= 70:
        return "A"
    if score >= 60:
        return "B"
    if score >= 50:
        return "C"
    if score >= 40:
        return "D"
    return "F"


print(f"Score: 85 | Grade: {get_grade(85)}")
print(f"Score: 65 | Grade: {get_grade(65)}")
print(f"Score: 45 | Grade: {get_grade(45)}")
print(f"Score: 110 | Grade: {get_grade(110)}")
