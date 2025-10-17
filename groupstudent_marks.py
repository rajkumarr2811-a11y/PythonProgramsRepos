# Program 2 - Group Students by Marks (Using Dictionary)

students = {'Alice': 85, 'Bob': 75, 'Charlie': 85, 'David': 92, 'Eve': 75}
grouped = {}

for name, mark in students.items():
    if mark not in grouped:
        grouped[mark] = [name]
    else:
        grouped[mark].append(name)

print("\nGrouped Students by Marks:")
print(grouped)