def analyse(numbers):
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)

    return minimum, maximum, average


scores = [85, 72, 90, 68, 95, 78]

lowest, highest, average = analyse(scores)

print(f"Minimum score: {lowest}")
print(f"Maximum score: {highest}")
print(f"Average score: {average:.2f}")
