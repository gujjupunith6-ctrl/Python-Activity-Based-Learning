# Pseudocode

```
BEGIN
    DISPLAY heading
    subjects = ("Maths", "Physics", "Chemistry", "English", "Computer")
    pass_mark = 40, weak_average = 60
    FOR EACH test set DO
        DISPLAY table header
        ranks = empty list, weak_subjects = empty list
        FOR EACH student row DO
            UNPACK row INTO name, marks
            total = 0, failed = false
            FOR EACH mark IN marks DO
                ADD mark TO total
                IF mark < 40 THEN failed = true
            DISPLAY name, marks, total, average and PASS/FAIL
            APPEND [name, total] TO ranks
        FOR column = 0 TO 4 DO
            column_total = sum of marks[column] over all rows
            average = column_total / number of students
            IF average < 60 THEN APPEND subject TO weak_subjects
            DISPLAY subject total and average
        Sort ranks by total descending, then by name ascending
        DISPLAY ranking and weak subjects
    END FOR
END
```
