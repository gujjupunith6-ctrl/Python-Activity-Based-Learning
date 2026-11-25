# Algorithm

1. Start, set the subject tuple and the two threshold marks.
2. Store each test set as a nested list of [name, marks list] rows.
3. Print the table header with all subject names.
4. For each student row, unpack name and marks and calculate the total.
5. Check every mark against the pass mark and mark the result as PASS or FAIL.
6. For each subject column, loop through all rows and calculate the column total and average.
7. Add a subject to the weak list if its average is below 60.
8. Build a rank list of [name, total] pairs and sort it by total and then by name.
9. Print the ranking and the weak subjects.
10. Repeat for the next test set and stop.
