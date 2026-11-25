# Python Activity-Based Learning
# Case Study 4: Railway Fare and Reservation Calculator
# Name: Gujju Punith Venkat Reddy      Roll No: 26000509
# Concepts used: variables, data types, operators, if/elif, loops,
#                strings, lists, tuples, tuple unpacking

print("=" * 72)
print("RAILWAY FARE AND RESERVATION CALCULATOR")
print("Gujju Punith Venkat Reddy | 26000509")
print("=" * 72)

# Rate per km: SL 0.50, 3A 1.20, 2A 1.80, 1A 3.00
# Distance surcharge: 10% above 100 km, 20% above 500 km.
# Concession: 50% below 12 years, 30% at 60 years and above.
# Reservation fee: SL 40, 3A 60, 2A 80, 1A 100.
# Cancellation penalty: 5% before 48 hrs, 25% within 12 to 48 hrs,
# 50% within 12 hrs of departure.
test_sets = [
    [
        ("Ananya", 10, "SL", 240, 72),
        ("Bharath", 35, "3A", 620, 20),
        ("Chandra", 65, "2A", 150, 60),
        ("Deepa", 28, "1A", 850, 6),
    ],
    [
        ("Eswar", 8, "SL", 90, 50),
        ("Fathima", 42, "3A", 430, 30),
    ],
]

for set_number in range(len(test_sets)):
    passengers = test_sets[set_number]
    print()
    print("-" * 72)
    print("TEST CASE", set_number + 1, "| passengers:", len(passengers))
    print("-" * 72)
    print("{:<10} {:<5} {:<5} {:<7} {:<12} {:<10} {:<12}".format(
        "Name", "Age", "Class", "Km", "Base fare", "Concession", "Payable"))

    total_collected = 0
    total_penalty = 0
    for name, age, travel_class, distance, hours_left in passengers:
        if travel_class == "SL":
            rate = 0.50
            reservation = 40
        elif travel_class == "3A":
            rate = 1.20
            reservation = 60
        elif travel_class == "2A":
            rate = 1.80
            reservation = 80
        else:
            rate = 3.00
            reservation = 100

        base = distance * rate
        if distance > 500:
            base = base + base * 0.20
        elif distance > 100:
            base = base + base * 0.10

        concession_rate = 0
        if age < 12:
            concession_rate = 0.50
        elif age >= 60:
            concession_rate = 0.30
        concession = base * concession_rate

        payable = base - concession + reservation

        if hours_left > 48:
            penalty_rate = 0.05
        elif hours_left >= 12:
            penalty_rate = 0.25
        else:
            penalty_rate = 0.50
        penalty = payable * penalty_rate

        print("{:<10} {:<5} {:<5} {:<7} {:<12.2f} {:<10.2f} {:<12.2f}".format(
            name, age, travel_class, distance, base, concession, payable))
        print("           Reservation Rs.", reservation,
              "| cancellation in", hours_left, "hrs -> penalty Rs.",
              round(penalty, 2), "| refund Rs.", round(payable - penalty, 2))

        total_collected = total_collected + payable
        total_penalty = total_penalty + penalty

    print("Total fare collected: Rs.", round(total_collected, 2))
    print("Total cancellation penalty retained: Rs.", round(total_penalty, 2))

print()
print("=" * 72)
print("END OF RAILWAY FARE REPORT")
print("=" * 72)
