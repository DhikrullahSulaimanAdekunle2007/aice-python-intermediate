import csv

filename = "students.csv"

students = [
    {"name": "Dhikrullah Sulaiman", "country": "Nigeria", "score": 85},
    {"name": "Amara Johnson", "country": "Ghana", "score": 92},
    {"name": "David Smith", "country": "Kenya", "score": 76},
    {"name": "Sarah Williams", "country": "Rwanda", "score": 88}
]

with open(filename, "w", newline="") as file:
    fieldnames = ["name", "country", "score"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(students)

with open(filename, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(f"Name: {row['name']:<22} | Country: {row['country']:<10} | Score: {row['score']}")

