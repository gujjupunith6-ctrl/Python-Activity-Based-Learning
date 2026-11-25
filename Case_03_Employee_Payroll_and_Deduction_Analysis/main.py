# Python Activity-Based Learning
# Case Study 3: Employee Payroll and Deduction Analysis
# Name: Gujju Punith Venkat Reddy      Roll No: 26000509
# Concepts used: variables, data types, operators, if/elif, loops,
#                strings, lists, tuples, tuple unpacking

print("=" * 72)
print("EMPLOYEE PAYROLL AND DEDUCTION ANALYSIS")
print("Gujju Punith Venkat Reddy | 26000509")
print("=" * 72)

# Rules: overtime is paid at Rs. 120 per hour, maximum 20 hours.
# Provident fund is 12% of basic pay.
# Tax slabs on gross salary: up to 25000 - nil,
# next 15000 @ 5%, next 20000 @ 10%, balance above 60000 @ 15%.
test_sets = [
    [
        ("Ramesh", 30000, 4500, 10, 2000),
        ("Suresh", 22000, 3000, 0, 1000),
        ("Anitha", 48000, 7000, 18, 5000),
    ],
    [
        ("Kavya", 60000, 9000, 20, 8000),
        ("Mahesh", 18000, 2000, 5, 0),
    ],
]

for set_number in range(len(test_sets)):
    employees = test_sets[set_number]
    print()
    print("-" * 72)
    print("TEST CASE", set_number + 1, "| employees:", len(employees))
    print("-" * 72)

    for record in employees:
        name, basic, allowance, overtime_hours, incentive = record
        if overtime_hours > 20:
            paid_hours = 20
        else:
            paid_hours = overtime_hours

        overtime = paid_hours * 120
        gross = basic + allowance + overtime + incentive

        provident_fund = basic * 0.12
        tax = 0
        taxable = gross
        if taxable > 25000:
            slab = min(taxable - 25000, 15000)
            tax = tax + slab * 0.05
        if taxable > 40000:
            slab = min(taxable - 40000, 20000)
            tax = tax + slab * 0.10
        if taxable > 60000:
            slab = taxable - 60000
            tax = tax + slab * 0.15

        deduction = provident_fund + tax
        net = gross - deduction

        print()
        print("  Salary statement for", name)
        print("  " + "-" * 44)
        print("  {:<24} {:>10.2f}".format("Basic pay", basic))
        print("  {:<24} {:>10.2f}".format("Allowance", allowance))
        print("  {:<24} {:>10.2f}".format("Overtime (" + str(paid_hours) + " hrs)", overtime))
        print("  {:<24} {:>10.2f}".format("Incentive", incentive))
        print("  {:<24} {:>10.2f}".format("GROSS SALARY", gross))
        print("  " + "-" * 44)
        print("  {:<24} {:>10.2f}".format("Provident fund (12%)", provident_fund))
        print("  {:<24} {:>10.2f}".format("Income tax", tax))
        print("  {:<24} {:>10.2f}".format("TOTAL DEDUCTION", deduction))
        print("  {:<24} {:>10.2f}".format("NET SALARY", net))

    total_net = 0
    highest_name = ""
    highest_net = 0
    for name, basic, allowance, overtime_hours, incentive in employees:
        hours = min(overtime_hours, 20)
        gross = basic + allowance + hours * 120 + incentive
        tax = 0
        if gross > 25000:
            tax = tax + min(gross - 25000, 15000) * 0.05
        if gross > 40000:
            tax = tax + min(gross - 40000, 20000) * 0.10
        if gross > 60000:
            tax = tax + (gross - 60000) * 0.15
        net = gross - basic * 0.12 - tax
        total_net = total_net + net
        if net > highest_net:
            highest_net = net
            highest_name = name
    print()
    print("  Summary: total net payroll = Rs.", round(total_net, 2),
          "| highest take-home =", highest_name)
    print("  Average net salary = Rs.", round(total_net / len(employees), 2))

print()
print("=" * 72)
print("END OF PAYROLL REPORT")
print("=" * 72)
