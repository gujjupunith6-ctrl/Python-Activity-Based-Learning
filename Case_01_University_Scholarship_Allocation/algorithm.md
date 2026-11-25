# Algorithm

1. Start and print the report heading.
2. Store every test set as a list of applicant tuples and a quota value.
3. For each test set, take one applicant tuple and unpack it into name, roll, aggregate, lowest mark, attendance and income.
4. Check aggregate, lowest subject mark, attendance and income one by one and note the first failed condition.
5. If no condition fails, decide the scholarship amount from the aggregate slab and add the student to the eligible list.
6. Otherwise add the student to the rejected list with the reason.
7. Sort the eligible list with selection sort using aggregate, attendance, lowest mark and roll number as keys.
8. Display ranks, mark the first 'quota' students as selected and print the rejected applications.
9. Add the amounts of selected students and print the total.
10. Repeat for the next test set and stop after all test sets are processed.
