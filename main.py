marks = {}

for student in range(1, 6):
    mark = float(input(f"Enter marks for student {student}: "))
    marks[f"Student {student}"] = mark

total = sum(marks.values())
average = total / len(marks)
highest = max(marks.values())
lowest = min(marks.values())

print("Total marks:", total)
print("Average marks:", average)
print("Highest marks:", highest)
print("Lowest marks:", lowest)