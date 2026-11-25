# Tuple-Based Course Registration Validation

**Name:** Gujju Punith Venkat Reddy  
**Roll number:** 26000509  
**Case study:** 10 (from the activity sheet, case 64)  
**Topics used:** tuples, nested tuples, tuple methods, unpacking, membership test, lists, loops

## Problem statement

Course registrations are stored as tuples containing a student name, roll
number and a tuple of selected course codes. The program must check each selection against
valid course codes, duplicate selections, banned combinations, minimum and maximum course
limits and duplicate roll numbers. It must list valid and invalid students separately.

## Objectives

- To represent a registration as a tuple with a nested tuple of courses.
- To unpack the record and loop through the selected courses.
- To use tuple methods such as count and the 'in' operator for validation.
- To detect banned course combinations from a list of pairs.
- To list valid registrations and all reasons for rejection.

## Assumptions

- Valid courses are CS101, CS102, EC101, MA101, PH101, ST101 and EN101.
- CS101 with EC101 and MA101 with ST101 are banned combinations.
- A student must select at least two and at most three courses.
- Two students cannot use the same roll number.
- An empty tuple means that no course was selected.

## Concepts used

tuples, nested tuples, tuple methods, unpacking, membership test, lists, loops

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

Tuple operations such as count and membership tests made the registration
checks short and clear. Nested tuples helped keep each student's courses together with the
student details. All rules were applied with basic loops and conditions only. The program
prints every violation reason, so it is easy to see why a registration was rejected.
