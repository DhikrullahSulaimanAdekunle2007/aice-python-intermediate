def safe_divide(num1, num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        return "Error: Cannot divide by zero."


def safe_convert(value):
    try:
        return int(value)
    except ValueError:
        return f"Error: Cannot convert '{value}' to an integer."


def safe_list_access(items, index):
    try:
        return items[index]
    except IndexError:
        return f"Error: Index {index} is out of range."


print("Safe Division:")
print(safe_divide(10, 2))
print(safe_divide(10, 0))

print("\nSafe Conversion:")
print(safe_convert("42"))
print(safe_convert("hello"))

print("\nSafe List Access:")
countries = ["Nigeria", "Ghana", "Kenya"]
print(safe_list_access(countries, 1))
print(safe_list_access(countries, 5))
