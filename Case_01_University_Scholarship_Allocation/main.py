# Python Activity-Based Learning
# Case Study 1: University Scholarship Allocation
# Name: Gujju Punith Venkat Reddy      Roll No: 26000509
# Concepts used: variables, data types, operators, if/elif, loops,
#                strings, lists, tuples, tuple unpacking

print("=" * 72)
print("UNIVERSITY SCHOLARSHIP ALLOCATION")
print("Gujju Punith Venkat Reddy | 26000509")
print("=" * 72)

# Each applicant is a tuple:
# (name, roll number, aggregate marks, lowest subject mark, attendance, income)
test_sets = [
    (
        [
            ("Aarav", 260001, 91, 78, 94, 320000),
            ("Diya", 260002, 88, 61, 89, 410000),
            ("Karan", 260003, 76, 57, 84, 250000),
            ("Meera", 260004, 82, 52, 91, 620000),
            ("Ravi", 260005, 93, 76, 94, 480000),
            ("Sita", 260006, 74, 60, 82, 180000),
        ],
        4,
    ),
    (
        [
            ("Nisha", 260101, 86, 58, 88, 300000),
            ("Vikram", 260102, 86, 72, 88, 300000),
            ("Anil", 260103, 81, 55, 79, 220000),
            ("Priya", 260104, 95, 82, 96, 700000),
        ],
        2,
    ),
    (
        [
            ("Rahul", 260201, 66, 45, 76, 100000),
            ("Lakshmi", 260202, 79, 56, 85, 450000),
        ],
        1,
    ),
]

for set_number in range(len(test_sets)):
    applicants, quota = test_sets[set_number]
    print()
    print("-" * 72)
    print("TEST CASE", set_number + 1, "| applicants:", len(applicants), "| quota:", quota)
    print("-" * 72)

    eligible = []
    rejected = []

    for record in applicants:
        name, roll, aggregate, lowest, attendance, income = record
        reason = ""
        if aggregate < 75:
            reason = "aggregate below 75"
        elif lowest < 55:
            reason = "subject minimum below 55"
        elif attendance < 80:
            reason = "attendance below 80"
        elif income > 500000:
            reason = "income above 500000"

        if reason != "":
            rejected.append((name, reason))
        else:
            if aggregate >= 90:
                amount = 50000
            elif aggregate >= 85:
                amount = 40000
            elif aggregate >= 80:
                amount = 30000
            else:
                amount = 20000
            eligible.append([name, roll, aggregate, lowest, attendance, amount])

    # Selection sort: aggregate, then attendance, then lowest subject mark,
    # then smaller roll number. No built-in sort is used.
    for i in range(len(eligible)):
        best = i
        for j in range(i + 1, len(eligible)):
            change = False
            if eligible[j][2] > eligible[best][2]:
                change = True
            elif eligible[j][2] == eligible[best][2]:
                if eligible[j][4] > eligible[best][4]:
                    change = True
                elif eligible[j][4] == eligible[best][4]:
                    if eligible[j][3] > eligible[best][3]:
                        change = True
                    elif eligible[j][3] == eligible[best][3] and eligible[j][1] < eligible[best][1]:
                        change = True
            if change:
                best = j
        temp = eligible[i]
        eligible[i] = eligible[best]
        eligible[best] = temp

    print("Eligible applicants (ranked):")
    print("{:<4} {:<12} {:<10} {:<10} {:<12} {:<10}".format(
        "Rank", "Name", "Aggregate", "Attendance", "Lowest sub", "Amount"))
    if len(eligible) == 0:
        print("  No applicant satisfied all four conditions.")
    for i in range(len(eligible)):
        name, roll, aggregate, lowest, attendance, amount = eligible[i]
        mark = "SELECTED" if i < quota else "waitlist"
        print("{:<4} {:<12} {:<10} {:<10} {:<12} {:>6}  {}".format(
            i + 1, name, aggregate, str(attendance) + "%", lowest, amount, mark))

    print("Rejected applications:")
    if len(rejected) == 0:
        print("  None")
    for name, reason in rejected:
        print("  " + name + " - " + reason)

    total_award = 0
    for i in range(min(quota, len(eligible))):
        total_award = total_award + eligible[i][5]
    print("Selected:", min(quota, len(eligible)), " Total scholarship: Rs.", total_award)

print()
print("=" * 72)
print("END OF SCHOLARSHIP REPORT")
print("=" * 72)
