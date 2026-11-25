# Python Activity-Based Learning
# Case Study 10: Tuple-Based Course Registration Validation
# Name: Gujju Punith Venkat Reddy      Roll No: 26000509
# Concepts used: variables, data types, operators, loops, if/elif,
#                strings, lists, tuples, tuple operations, unpacking

print("=" * 72)
print("TUPLE-BASED COURSE REGISTRATION VALIDATION")
print("Gujju Punith Venkat Reddy | 26000509")
print("=" * 72)

valid_courses = ("CS101", "CS102", "EC101", "MA101", "PH101", "ST101", "EN101")
banned_pairs = [("CS101", "EC101"), ("MA101", "ST101")]

# Each record is (name, roll number, tuple of selected course codes).
test_sets = [
    [
        ("Aarav", 260001, ("CS101", "MA101", "EN101")),
        ("Diya", 260002, ("CS101", "EC101", "PH101")),
        ("Karan", 260001, ("CS102", "ST101")),
        ("Meera", 260004, ("CS101", "CS101", "MA101")),
        ("Ravi", 260005, ("CS999", "PH101")),
        ("Sita", 260006, ("EC101",)),
    ],
    [
        ("Nisha", 260101, ("MA101", "ST101", "EN101")),
        ("Vikram", 260102, ("CS102", "PH101")),
        ("Anil", 260103, ()),
        ("Priya", 260104, ("EN101", "PH101", "CS101")),
    ],
]

for set_number in range(len(test_sets)):
    registrations = test_sets[set_number]
    print()
    print("-" * 72)
    print("TEST CASE", set_number + 1, "| records:", len(registrations))
    print("-" * 72)

    seen_rolls = []
    valid_students = []
    invalid_students = []

    for record in registrations:
        name, roll, courses = record
        problems = []

        for course in courses:
            if course not in valid_courses:
                problems.append("unknown course " + course)
            if courses.count(course) > 1:
                problems.append("duplicate course " + course)
                break

        for first, second in banned_pairs:
            if first in courses and second in courses:
                problems.append("banned combination " + first + " + " + second)

        if len(courses) < 2:
            problems.append("fewer than two courses")
        if len(courses) > 3:
            problems.append("more than three courses")
        if roll in seen_rolls:
            problems.append("roll number already registered")
        else:
            seen_rolls.append(roll)

        # remove repeated reasons but keep the order in which they were found
        unique_problems = []
        for problem in problems:
            if problem not in unique_problems:
                unique_problems.append(problem)

        print()
        print("  Student:", name, "| roll:", roll)
        print("  Courses:", courses)
        if len(unique_problems) == 0:
            print("  Status : VALID")
            valid_students.append((name, roll, courses))
        else:
            print("  Status : INVALID")
            for problem in unique_problems:
                print("     - " + problem)
            invalid_students.append(name)

    print()
    print("  Valid registrations:", len(valid_students))
    for name, roll, courses in valid_students:
        print("    ", name, "-", roll, "-", courses)
    print("  Invalid registrations:", len(invalid_students), "-",
          ", ".join(invalid_students))

print()
print("=" * 72)
print("END OF REGISTRATION VALIDATION")
print("=" * 72)
