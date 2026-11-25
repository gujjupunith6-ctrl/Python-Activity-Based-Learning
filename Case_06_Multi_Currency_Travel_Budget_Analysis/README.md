# Multi-Currency Travel Budget Analysis

**Name:** Gujju Punith Venkat Reddy  
**Roll number:** 26000509  
**Case study:** 6 (from the activity sheet, case 9)  
**Topics used:** tuples, tuple unpacking, lists, loops, conditions, strings, percentage calculation

## Problem statement

A student planning a foreign trip has expenses in different currencies.
Each expense must be converted into rupees using the given exchange rates, and a conversion
fee must be added. The total spending is then compared with the budget, and the category
with the largest spending is identified.

## Objectives

- To store exchange rates and expenses as tuples.
- To convert foreign currency amounts into rupees using loops.
- To add a conversion fee for every expense.
- To compare total spending with the budget and report the balance or excess.
- To find the largest expense category using parallel lists.

## Assumptions

- Rates in rupees are USD 83.20, EUR 90.50, GBP 106.40 and INR 1.00.
- Conversion fee is 2 percent of the converted amount for every expense.
- Rates are fixed and supplied in the problem.
- Expense categories are repeated under the same name so they can be grouped.
- The budget is supplied for each test set.

## Concepts used

tuples, tuple unpacking, lists, loops, conditions, strings, percentage calculation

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

The program converted all expenses into one currency and compared them
with the budget. Tuple unpacking made the expense records easy to read, and two parallel
lists were enough to group the categories instead of using a dictionary. The output clearly
shows the conversion fee, total spending and the largest category.
