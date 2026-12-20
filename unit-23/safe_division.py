def safe_divide(a, b):
    if b == 0:
        return None, "Error: Division by zero is not allowed."

    return a / b, None


result, error = safe_divide(20, 4)

if error:
    print(f"Invalid operation: {error}")
else:
    print(f"Successful operation: 20 / 4 = {result}")


result, error = safe_divide(20, 0)

if error:
    print(f"Invalid operation: {error}")
else:
    print(f"Successful operation: {result}")
