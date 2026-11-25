# Python Activity-Based Learning
# Case Study 7: Advanced Numeric Pattern Generator
# Name: Gujju Punith Venkat Reddy      Roll No: 26000509
# Concepts used: variables, data types, operators, nested loops,
#                strings, lists, if/elif, pattern generation

print("=" * 72)
print("ADVANCED NUMERIC PATTERN GENERATOR - HOLLOW DIAMOND")
print("Gujju Punith Venkat Reddy | 26000509")
print("=" * 72)

# The user dimension must be a whole number from 1 to 9.
# The number printed on each row is the row number.
sizes = [4, 5, 7, 0, 11, 6]

for set_number in range(len(sizes)):
    n = sizes[set_number]
    print()
    print("-" * 72)
    print("TEST CASE", set_number + 1, "| requested size:", n)
    print("-" * 72)

    if n < 1 or n > 9:
        print("Invalid dimension. Please enter a whole number between 1 and 9.")
        print("No pattern generated for this test case.")
    else:
        for row in range(1, n + 1):
            line = ""
            for space in range(n - row):
                line = line + "  "
            line = line + str(row)
            if row > 1:
                for inside in range(2 * row - 3):
                    line = line + "  "
                line = line + str(row)
            print(line)

        for row in range(n - 1, 0, -1):
            line = ""
            for space in range(n - row):
                line = line + "  "
            line = line + str(row)
            if row > 1:
                for inside in range(2 * row - 3):
                    line = line + "  "
                line = line + str(row)
            print(line)

        print("Rows printed:", 2 * n - 1)

print()
print("=" * 72)
print("END OF PATTERN GENERATOR")
print("=" * 72)
