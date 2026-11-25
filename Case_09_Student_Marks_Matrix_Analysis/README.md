# Student Marks Matrix Analysis

**Name:** Gujju Punith Venkat Reddy  
**Roll number:** 26000509  
**Case study:** 9 (from the activity sheet, case 42)  
**Topics used:** nested lists, loops, tuples, unpacking, conditions, string formatting

## Problem statement

The marks of several students in five subjects are stored as a matrix.
The program must calculate total marks and average for each student, the average of each
subject, the rank list, the students who fail any subject and the subjects whose average is
below the expected level.

## Objectives

- To store student marks as a nested list.
- To calculate row-wise totals and averages.
- To calculate column-wise totals and averages for every subject.
- To rank students with a manual sorting method and a name tie-break.
- To identify failed students and low-average subjects.

## Assumptions

- There are five subjects and every student has marks in all of them.
- A student fails if any subject mark is below 40.
- A subject is treated as weak when its class average is below 60.
- Maximum marks for each subject are 100.
- A tie in total marks is resolved by alphabetical order of name.

## Concepts used

nested lists, loops, tuples, unpacking, conditions, string formatting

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

Nested lists made it natural to store a marks matrix and process it row by
row and column by column. The program reported individual results, subject averages, ranks
and weak subjects in one place. Manual sorting showed how ranking keys work without using
advanced functions. This case study covered most of the list concepts in the syllabus.
