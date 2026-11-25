# Python Activity-Based Learning
# Case Study 9: Student Marks Matrix Analysis
# Name: Gujju Punith Venkat Reddy      Roll No: 26000509
# Concepts used: variables, data types, operators, nested lists,
#                loops, strings, tuples, tuple unpacking

print("=" * 72)
print("STUDENT MARKS MATRIX ANALYSIS")
print("Gujju Punith Venkat Reddy | 26000509")
print("=" * 72)

subjects = ("Maths", "Physics", "Chemistry", "English", "Computer")
pass_mark = 40
weak_average = 60

test_sets = [
    [
        ["Aarav", [92, 88, 76, 81, 95]],
        ["Diya", [78, 65, 72, 88, 84]],
        ["Karan", [55, 42, 39, 61, 70]],
        ["Meera", [35, 58, 62, 75, 80]],
    ],
    [
        ["Nisha", [88, 91, 85, 79, 90]],
        ["Rahul", [35, 38, 40, 52, 45]],
        ["Sita", [55, 60, 58, 62, 65]],
    ],
    [
        ["Vikram", [30, 45, 40, 55, 60]],
        ["Anitha", [95, 93, 89, 92, 97]],
    ],
]

for set_number in range(len(test_sets)):
    records = test_sets[set_number]
    print()
    print("-" * 72)
    print("TEST CASE", set_number + 1, "| students:", len(records),
          "| subjects:", len(subjects))
    print("-" * 72)

    header = "{:<10}".format("Student")
    for subject in subjects:
        header = header + "{:<11}".format(subject)
    header = header + "{:<8} {:<8} {:<8}".format("Total", "Average", "Result")
    print(header)

    ranks = []
    weak_subjects = []
    for row in records:
        name, marks = row
        total = 0
        failed = False
        line = "{:<10}".format(name)
        for mark in marks:
            line = line + "{:<11}".format(mark)
            total = total + mark
            if mark < pass_mark:
                failed = True
        average = total / len(marks)
        result = "PASS" if not failed else "FAIL"
        print(line + "{:<8} {:<8.2f} {:<8}".format(total, average, result))
        ranks.append([name, total])

    print()
    print("Subject-wise averages:")
    column_totals = []
    for column in range(len(subjects)):
        column_total = 0
        for row in records:
            name, marks = row
            column_total = column_total + marks[column]
        column_totals.append(column_total)
        average = column_total / len(records)
        message = ""
        if average < weak_average:
            message = "  <-- low average"
            weak_subjects.append(subjects[column])
        print("  {:<12} total {:>5}  average {:>6.2f}{}".format(
            subjects[column], column_total, average, message))

    # Rank by total marks, then by name when totals are equal.
    for i in range(len(ranks)):
        best = i
        for j in range(i + 1, len(ranks)):
            if ranks[j][1] > ranks[best][1]:
                best = j
            elif ranks[j][1] == ranks[best][1] and ranks[j][0] < ranks[best][0]:
                best = j
        temp = ranks[i]
        ranks[i] = ranks[best]
        ranks[best] = temp

    print()
    print("Ranking:")
    for i in range(len(ranks)):
        name, total = ranks[i]
        print("  {}. {:<10} total {}".format(i + 1, name, total))
    if len(weak_subjects) == 0:
        print("No subject has an average below", weak_average)
    else:
        print("Subjects needing attention:", ", ".join(weak_subjects))

print()
print("=" * 72)
print("END OF MARKS MATRIX REPORT")
print("=" * 72)
