# Algorithm

1. Start and display the heading.
2. Store valid courses in a tuple and banned pairs in a list of tuples.
3. Store each registration as (name, roll, course tuple) in a test set.
4. Unpack one registration into name, roll and courses.
5. For every course, check whether it is in the valid courses tuple.
6. Use courses.count(course) to find duplicate selections.
7. Check each banned pair with the 'in' operator.
8. Check the number of courses and whether the roll number was already seen.
9. Remove repeated reasons and print the status with all reasons.
10. Collect valid and invalid students, then print both lists.
11. Repeat for the next test set and stop.
