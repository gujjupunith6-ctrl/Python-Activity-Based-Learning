# Progressive Electricity Billing

**Name:** Gujju Punith Venkat Reddy  
**Roll number:** 26000509  
**Case study:** 2 (from the activity sheet, case 2)  
**Topics used:** variables, operators, if/elif, loops, strings, lists, tuples, tuple unpacking

## Problem statement

A household electricity bill has to be calculated from the units consumed in
each month. The tariff is progressive, that is, every slab of consumption has a different
rate. A fixed charge is added to every bill, a surcharge is added for heavy usage and a
rebate is given to low-usage households. The program also compares neighbouring months and
reports an unusual increase in the bill.

## Objectives

- To calculate energy charges slab by slab using loops and arithmetic operators.
- To add fixed charge, surcharge and rebate under the correct conditions.
- To store monthly readings as tuples and unpack them in a loop.
- To compare the current bill with the previous month and print an alert.
- To display a monthly bill table and the total for the period.

## Assumptions

- Slab rates are: first 100 units Rs. 3, next 100 units Rs. 5, next 200 units Rs. 7 and above 400 units Rs. 9.
- Fixed charge is Rs. 50 for every month.
- A surcharge of 5 percent is charged when consumption is more than 300 units.
- A rebate of Rs. 50 is given when consumption is 100 units or less.
- An increase of more than 20 percent over the previous month is treated as unusual.

## Concepts used

variables, operators, if/elif, loops, strings, lists, tuples, tuple unpacking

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

The program successfully computes progressive electricity bills for different
households. Using nested if statements for the slabs kept the calculation clear, and tuple
unpacking made the monthly loop easy to read. The comparison with the previous month found
sudden increases in consumption. The same method can be used for any number of months.
