# Pseudocode

```
BEGIN
    DISPLAY heading
    valid_courses = (CS101, CS102, EC101, MA101, PH101, ST101, EN101)
    banned_pairs = [(CS101, EC101), (MA101, ST101)]
    FOR EACH test set DO
        seen_rolls = empty list
        valid_students = empty list, invalid_students = empty list
        FOR EACH registration DO
            UNPACK registration INTO name, roll, courses
            problems = empty list
            FOR EACH course IN courses DO
                IF course NOT IN valid_courses THEN
                    ADD "unknown course" TO problems
                IF courses.count(course) > 1 THEN
                    ADD "duplicate course" TO problems
                    BREAK
            FOR EACH (first, second) IN banned_pairs DO
                IF first IN courses AND second IN courses THEN
                    ADD "banned combination" TO problems
            IF length(courses) < 2 THEN ADD "fewer than two courses"
            IF length(courses) > 3 THEN ADD "more than three courses"
            IF roll IN seen_rolls THEN ADD "roll already registered"
            ELSE APPEND roll TO seen_rolls
            REMOVE repeated problems
            IF problems is empty THEN
                DISPLAY VALID and add to valid_students
            ELSE
                DISPLAY every problem and add to invalid_students
        DISPLAY valid and invalid registration lists
    END FOR
END
```
