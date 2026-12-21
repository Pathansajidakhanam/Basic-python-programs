
students = {}

for i in range(10):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks

total = 0
highest = -1
lowest = 101
high_name = ""
low_name = ""

for name in students:
    marks = students[name]
    total += marks

    if marks > highest:
        highest = marks
        high_name = name

    if marks < lowest:
        lowest = marks
        low_name = name

average = total / 10

print("\nStudent Performance Report")
print("Total Marks:", total)
print("Highest Scorer:", high_name)
print("Lowest Scorer:", low_name)
print("Class Average:", average)

print("\nStudents scoring above 75:")
for name in students:
    if students[name] > 75:
        print(name)

print("\nStudents sorted by marks:")
sorted_students = sorted(students.items(), key=lambda x: x[1])

for name, marks in sorted_students:
    print(name, ":", marks)
