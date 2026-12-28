def get_valid_age():
    while True:
        try:
            age = int(input("Enter your age (16-100): "))
            if 16 <= age <= 100:
                return age
            print("Age must be between 16 and 100.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_valid_score():
    while True:
        try:
            score = float(input("Enter your score (0-100): "))
            if 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


age = get_valid_age()
score = get_valid_score()

print("\nValidated Information")
print(f"Age: {age}")
print(f"Score: {score}")
