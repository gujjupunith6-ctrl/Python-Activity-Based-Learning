# University Scholarship Allocation

**Name:** Gujju Punith Venkat Reddy  
**Roll number:** 26000509  
**Case study:** 1 (from the activity sheet, case 1)  
**Topics used:** variables, data types, operators, conditions, loops, strings, lists, tuples, tuple unpacking

## Problem statement

The university wants to give scholarships to deserving students from a fixed
quota. Every application has aggregate marks, the lowest marks in any subject, attendance
percentage and family income. A student is eligible only when all four conditions are
satisfied. Eligible students must be ranked, and students with the same aggregate must be
separated by fixed tie-breaking rules. My program reads the applications, displays the
eligible and rejected students and calculates the total scholarship amount.

## Objectives

- To check four eligibility conditions for every applicant using if/elif statements.
- To store each application as a tuple and unpack it inside a loop.
- To rank the eligible students without using any built-in sorting function.
- To apply tie-breaking rules in the order attendance, lowest subject mark and roll number.
- To print a neat ranked list and the total amount awarded.

## Assumptions

- Aggregate marks must be 75 or more and no subject may be below 55.
- Attendance must be 80 percent or more and income must not exceed Rs. 5,00,000.
- Scholarship slabs are 90 and above = 50000, 85-89 = 40000, 80-84 = 30000 and 75-79 = 20000.
- The quota is supplied along with each set of applications.
- If the number of eligible students is less than the quota, all eligible students get the award.

## Concepts used

variables, data types, operators, conditions, loops, strings, lists, tuples, tuple unpacking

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

Thus the program checks all four scholarship conditions and prepares a ranked
list of eligible students. The tie-breaking rules made the ranking fixed and fair. I could
complete the whole task with tuples, lists, loops and conditional statements only, without
using classes or functions. The same logic can be reused for a larger data set by adding
more applicant tuples.
