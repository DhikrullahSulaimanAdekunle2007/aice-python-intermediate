def convert_input():
    try:
        value = input("Enter a number: ")
        number = float(value)
    except ValueError:
        print("Invalid input. Please enter a valid number.")
    else:
        print(f"Conversion successful: {number}")
    finally:
        print("Input conversion operation complete.")


def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return f"Valid age: {age}"


convert_input()

try:
    print(validate_age(-5))
except ValueError as e:
    print(f"Age validation failed: {e}")
