# Python Activity-Based Learning
# Case Study 5: Retail Billing with Multiple Discount Rules
# Name: Gujju Punith Venkat Reddy      Roll No: 26000509
# Concepts used: variables, data types, operators, if/elif, loops,
#                strings, lists, tuples, tuple unpacking

print("=" * 72)
print("RETAIL BILLING WITH MULTIPLE DISCOUNT RULES")
print("Gujju Punith Venkat Reddy | 26000509")
print("=" * 72)

# Category taxes: Grocery 5%, Clothing 12%, Electronics 18%.
# Discount on the pre-tax bill: 10% above 5000, 5% above 3000.
# Maximum concession allowed is Rs. 750.
test_sets = [
    [
        ("G101", "Grocery", 3, 250),
        ("C204", "Clothing", 2, 1200),
        ("E310", "Electronics", 1, 4500),
    ],
    [
        ("G102", "Grocery", 5, 180),
        ("C205", "Clothing", 1, 899),
        ("E311", "Electronics", 2, 2200),
    ],
    [
        ("G103", "Grocery", 1, 450),
        ("E312", "Electronics", 1, 8500),
    ],
]

for set_number in range(len(test_sets)):
    cart = test_sets[set_number]
    print()
    print("-" * 72)
    print("TEST CASE", set_number + 1, "| items:", len(cart))
    print("-" * 72)
    print("{:<8} {:<12} {:<6} {:<10} {:<10} {:<10}".format(
        "Code", "Category", "Qty", "Unit price", "Line total", "Tax"))

    subtotal = 0
    total_tax = 0
    for code, category, quantity, unit_price in cart:
        line_total = quantity * unit_price
        if category == "Grocery":
            tax_rate = 0.05
        elif category == "Clothing":
            tax_rate = 0.12
        else:
            tax_rate = 0.18
        tax = line_total * tax_rate
        subtotal = subtotal + line_total
        total_tax = total_tax + tax
        print("{:<8} {:<12} {:<6} {:<10.2f} {:<10.2f} {:<10.2f}".format(
            code, category, quantity, unit_price, line_total, tax))

    if subtotal > 5000:
        discount = subtotal * 0.10
    elif subtotal > 3000:
        discount = subtotal * 0.05
    else:
        discount = 0
    if discount > 750:
        discount = 750

    grand_total = subtotal - discount + total_tax
    print("  " + "-" * 44)
    print("  {:<28} {:>10.2f}".format("Subtotal", subtotal))
    print("  {:<28} {:>10.2f}".format("Tax (all categories)", total_tax))
    print("  {:<28} {:>10.2f}".format("Discount (capped at 750)", discount))
    print("  {:<28} {:>10.2f}".format("GRAND TOTAL", grand_total))

print()
print("=" * 72)
print("END OF RETAIL INVOICE")
print("=" * 72)
