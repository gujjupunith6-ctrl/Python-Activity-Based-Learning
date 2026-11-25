# Python Activity-Based Learning
# Case Study 6: Multi-Currency Travel Budget Analysis
# Name: Gujju Punith Venkat Reddy      Roll No: 26000509
# Concepts used: variables, data types, operators, if/elif, loops,
#                strings, lists, tuples, tuple unpacking

print("=" * 72)
print("MULTI-CURRENCY TRAVEL BUDGET ANALYSIS")
print("Gujju Punith Venkat Reddy | 26000509")
print("=" * 72)

# Exchange rates in rupees: USD 83.20, EUR 90.50, GBP 106.40, INR 1.00
# Conversion fee is 2% of the converted value.
rates = [("USD", 83.20), ("EUR", 90.50), ("GBP", 106.40), ("INR", 1.00)]

# Each expense is (category, amount, currency).
test_sets = [
    (
        [
            ("Flight", 600, "USD"),
            ("Hotel", 1200, "EUR"),
            ("Food", 350, "USD"),
            ("Local travel", 18000, "INR"),
        ],
        200000,
    ),
    (
        [
            ("Flight", 420, "GBP"),
            ("Hotel", 850, "USD"),
            ("Food", 210, "EUR"),
            ("Shopping", 30000, "INR"),
        ],
        150000,
    ),
    (
        [
            ("Flight", 300, "USD"),
            ("Hotel", 500, "EUR"),
            ("Food", 9000, "INR"),
        ],
        120000,
    ),
]

for set_number in range(len(test_sets)):
    expenses, budget = test_sets[set_number]
    print()
    print("-" * 72)
    print("TEST CASE", set_number + 1, "| budget: Rs.", budget)
    print("-" * 72)
    print("{:<14} {:<10} {:<6} {:<14} {:<10}".format(
        "Category", "Amount", "Curr", "Converted Rs.", "With fee"))

    category_names = []
    category_totals = []
    grand_total = 0

    for category, amount, currency in expenses:
        rate = 0
        for code, value in rates:
            if code == currency:
                rate = value
        if rate == 0:
            print("  Unknown currency in record:", category, currency)
            rate = 1

        converted = amount * rate
        fee = converted * 0.02
        with_fee = converted + fee
        grand_total = grand_total + with_fee

        found_at = -1
        for i in range(len(category_names)):
            if category_names[i] == category:
                found_at = i
        if found_at == -1:
            category_names.append(category)
            category_totals.append(with_fee)
        else:
            category_totals[found_at] = category_totals[found_at] + with_fee

        print("{:<14} {:<10} {:<6} {:<14.2f} {:<10.2f}".format(
            category, amount, currency, converted, with_fee))

    biggest = 0
    biggest_name = ""
    for i in range(len(category_totals)):
        if category_totals[i] > biggest:
            biggest = category_totals[i]
            biggest_name = category_names[i]

    print("  " + "-" * 44)
    print("  Total planned spending (with fees): Rs.", round(grand_total, 2))
    if grand_total <= budget:
        print("  Result: WITHIN BUDGET | balance Rs.", round(budget - grand_total, 2))
    else:
        print("  Result: OVER BUDGET | excess Rs.", round(grand_total - budget, 2))
    print("  Largest expense category:", biggest_name, "- Rs.", round(biggest, 2))
    print("  Conversion fee paid: Rs.", round(grand_total - (grand_total / 1.02), 2))

print()
print("=" * 72)
print("END OF TRAVEL BUDGET REPORT")
print("=" * 72)
