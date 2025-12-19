grades = []

length = int(input("How many grades will you input?: "))

for i in range(length):
    grade = float(input(f"Input grade {i + 1}: "))
    grades.append(grade)

total = 0

for j in grades:
    total += j

avg_grade = total / length

max = grades[0]
for y in grades:
    if y > max:
        max = y

max_grade = max

min = grades[0]
for x in grades:
    if x < min:
        min = x

min_grade = min

print(f"\n\nAverage grade: {str(avg_grade)}" )
print(f"Maximum grade: {str(max_grade)}" )
print(f"Minimum grade: {str(min_grade)}" )

if avg_grade < 75:
    print("\n\nFailed")
else:
    print("\n\nPassed")
