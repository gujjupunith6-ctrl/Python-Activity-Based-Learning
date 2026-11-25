# Advanced Numeric Pattern Generator

**Name:** Gujju Punith Venkat Reddy  
**Roll number:** 26000509  
**Case study:** 7 (from the activity sheet, case 27)  
**Topics used:** nested loops, strings, lists, validation, conditions, pattern generation

## Problem statement

The program must draw a hollow diamond using numbers. The size entered by
the user decides the number of rows, and the row number is printed at both ends of each
line. Only a limited size range is accepted. Invalid sizes must be rejected with a message
instead of producing a broken pattern.

## Objectives

- To generate a hollow diamond with correct spacing.
- To use nested loops for rows, leading spaces and inner gaps.
- To print the row number at both ends of every line.
- To validate the requested size before drawing.
- To handle odd and even sizes in the same program.

## Assumptions

- The size must be a whole number from 1 to 9.
- The printed number on a row is equal to the row number.
- The width of the pattern is 2 x size - 1 characters.
- There are 2 x size - 1 rows in a complete diamond.
- A size outside the range is reported as invalid and no pattern is printed.

## Concepts used

nested loops, strings, lists, validation, conditions, pattern generation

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

The nested loop pattern worked for both odd and even sizes. The validation
step stopped invalid inputs before any loops ran, which avoided misaligned output. Building
each line as a string first and printing it once made the alignment easy to control. This
case study gave good practice in nested loops and string handling.
