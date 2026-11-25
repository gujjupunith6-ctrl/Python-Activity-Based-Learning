# Python Activity-Based Learning
# Case Study 2: Progressive Electricity Billing
# Name: Gujju Punith Venkat Reddy      Roll No: 26000509
# Concepts used: variables, data types, operators, if/elif, loops,
#                strings, lists, tuples, tuple unpacking

print("=" * 72)
print("PROGRESSIVE ELECTRICITY BILLING")
print("Gujju Punith Venkat Reddy | 26000509")
print("=" * 72)

# Slab rates: first 100 units @ 3, next 100 @ 5, next 200 @ 7, above 400 @ 9
# Fixed charge 50, surcharge 5% when consumption is above 300 units,
# rebate 50 when consumption is 100 units or less.
households = [
    ("Reddy family", [("Jan", 120), ("Feb", 145), ("Mar", 260), ("Apr", 410)]),
    ("Sharma family", [("Jun", 85), ("Jul", 92), ("Aug", 150)]),
    ("Naidu family", [("Oct", 320), ("Nov", 305), ("Dec", 480)]),
]

for h in range(len(households)):
    family, months = households[h]
    print()
    print("-" * 72)
    print("TEST CASE", h + 1, "| household:", family)
    print("-" * 72)
    print("{:<6} {:<8} {:<14} {:<10} {:<10} {:<10}".format(
        "Month", "Units", "Energy charge", "Fixed", "Surcharge", "Net bill"))

    previous_bill = 0
    previous_month = ""
    for m in range(len(months)):
        month, units = months[m]
        charge = 0
        remaining = units

        slab_units = min(remaining, 100)
        charge = charge + slab_units * 3
        remaining = remaining - slab_units

        if remaining > 0:
            slab_units = min(remaining, 100)
            charge = charge + slab_units * 5
            remaining = remaining - slab_units

        if remaining > 0:
            slab_units = min(remaining, 200)
            charge = charge + slab_units * 7
            remaining = remaining - slab_units

        if remaining > 0:
            charge = charge + remaining * 9

        fixed = 50
        surcharge = 0
        rebate = 0
        if units > 300:
            surcharge = charge * 0.05
        if units <= 100:
            rebate = 50

        net = charge + fixed + surcharge - rebate
        print("{:<6} {:<8} {:<14.2f} {:<10} {:<10.2f} {:<10.2f}".format(
            month, units, charge, fixed, surcharge, net))

        if m > 0:
            change = ((net - previous_bill) / previous_bill) * 100
            if change > 20:
                print("       ALERT: bill increased by", round(change, 1),
                      "% from", previous_month, "- unusual increase")
        previous_bill = net
        previous_month = month

    total = 0
    for month, units in months:
        if units <= 100:
            slab1 = units * 3
            slab2 = 0
            slab3 = 0
            slab4 = 0
        else:
            slab1 = 300
            rest = units - 100
            slab2 = min(rest, 100) * 5
            slab3 = min(max(rest - 100, 0), 200) * 7
            slab4 = max(rest - 300, 0) * 9
        energy = slab1 + slab2 + slab3 + slab4
        extra = energy * 0.05 if units > 300 else 0
        discount = 50 if units <= 100 else 0
        total = total + energy + 50 + extra - discount
    print("Total bill for the period: Rs.", round(total, 2))

print()
print("=" * 72)
print("END OF ELECTRICITY BILL REPORT")
print("=" * 72)
