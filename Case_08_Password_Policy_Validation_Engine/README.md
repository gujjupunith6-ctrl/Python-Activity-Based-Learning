# Password Policy Validation Engine

**Name:** Gujju Punith Venkat Reddy  
**Roll number:** 26000509  
**Case study:** 8 (from the activity sheet, case 29)  
**Topics used:** string operations, loops, conditions, lists, tuples, unpacking, membership test

## Problem statement

A set of sample passwords has to be checked against a password policy.
The policy includes length, capital and small letters, digits, special characters, repeated
characters and prohibited words. For every failed rule, the program must print a clear
reason instead of only saying that the password is invalid.

## Objectives

- To examine every character of a password using a loop.
- To check for capital letters, small letters, digits and special characters.
- To detect a character repeated three times in a row.
- To search for prohibited words using the membership operator.
- To print every failed condition for each password.

## Assumptions

- A valid password must have at least 8 characters.
- Allowed special characters are !, @, #, $ and %.
- A character repeated three or more times consecutively is not allowed.
- Passwords must not contain admin, 123 or pass in any position.
- All passwords are supplied as strings in test lists.

## Concepts used

string operations, loops, conditions, lists, tuples, unpacking, membership test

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

The password checker reported every failed rule separately, which is more
useful than a single invalid message. Character scanning with loops and the 'in' operator
were enough to implement all rules. I did not use any regular expression or external
library, so the solution stays within the basic Python syllabus.
