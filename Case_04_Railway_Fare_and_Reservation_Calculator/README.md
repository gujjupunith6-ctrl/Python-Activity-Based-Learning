# Railway Fare and Reservation Calculator

**Name:** Gujju Punith Venkat Reddy  
**Roll number:** 26000509  
**Case study:** 4 (from the activity sheet, case 6)  
**Topics used:** operators, nested conditions, tuples, unpacking, loops, formatted strings

## Problem statement

Railway fare depends on the distance travelled and the class of travel.
Reservation charges differ for each class, and concessions are given to children and senior
citizens. If a ticket is cancelled, a penalty is charged according to the time left before
departure. The program calculates fare, concession, reservation charge, penalty and refund
for each passenger.

## Objectives

- To choose the rate per km and reservation fee from the travel class.
- To add a distance surcharge using conditional statements.
- To give age-based concessions to children and senior citizens.
- To calculate cancellation penalty under three time slabs.
- To print fare and refund details for several passengers.

## Assumptions

- Rates per km are SL 0.50, 3A 1.20, 2A 1.80 and 1A 3.00.
- Distance surcharge is 10% above 100 km and 20% above 500 km.
- Children below 12 years get 50% concession and passengers aged 60 or more get 30%.
- Reservation fee is not included in the concession calculation.
- Cancellation penalty is 5% above 48 hours, 25% between 12 and 48 hours and 50% within 12 hours.

## Concepts used

operators, nested conditions, tuples, unpacking, loops, formatted strings

## Files in this folder

- `main.py` - complete Python program with the test data
- `algorithm.md` - step-by-step algorithm
- `flowchart.md` - flowchart source
- `flowchart.png` - flowchart image
- `pseudocode.md` - pseudocode
- `test_cases.md` - the test cases and expected results
- `output.txt` - output of the program
- `output_screenshot*.png` - screenshots of the output
- `conclusion.md` - conclusion

## How to run

Open a terminal in this folder and type:

    python3 main.py

The program uses fixed sample data, so no keyboard input is needed.

## Conclusion

The fare calculator handled class-based rates, distance slabs, age
concessions and cancellation penalties correctly. I used tuple unpacking to keep each
passenger record short and easy to handle. The output shows the refund calculation clearly
for every passenger. This program strengthens the use of nested conditions in Python.
