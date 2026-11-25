# Employee Payroll and Deduction Analysis

**Name:** Gujju Punith Venkat Reddy  
**Roll number:** 26000509  
**Case study:** 3 (from the activity sheet, case 4)  
**Topics used:** arithmetic operators, if/elif slabs, loops, string formatting, tuples, unpacking

## Problem statement

The accounts section needs a formatted salary statement for each employee.
Gross salary is the sum of basic pay, allowance, overtime pay and incentive. Deductions are
provident fund at a fixed percentage and income tax calculated in slabs. The program prints
the statement for every employee and also finds the total and highest net salary.

## Objectives

- To compute gross salary from four different components.
- To restrict overtime pay to the maximum permitted hours.
- To calculate tax slab by slab instead of applying one flat rate.
- To print an aligned salary statement using string formatting.
- To find total payroll, average salary and the highest take-home pay.

## Assumptions

- Overtime is paid at Rs. 120 per hour and at most 20 hours are counted.
- Provident fund deduction is 12 percent of basic pay.
- Tax is nil up to Rs. 25000, 5% on the next Rs. 15000, 10% on the next Rs. 20000 and 15% above Rs. 60000.
- All amounts entered are valid positive numbers.
- The employee record is a tuple with five fields.

## Concepts used

arithmetic operators, if/elif slabs, loops, string formatting, tuples, unpacking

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

The payroll program produced a clean statement with all allowances and
deductions shown separately. Progressive tax calculation with if statements helped me
understand how slabs work in real salary processing. The formatted output made the report
easy to check. This program uses only the basic topics covered in the syllabus.
