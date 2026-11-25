# Pseudocode

```
BEGIN
    DISPLAY heading
    FOR EACH test set IN test_sets DO
        eligible = empty list, rejected = empty list
        FOR EACH applicant IN the test set DO
            UNPACK applicant INTO name, roll, aggregate, lowest,
                              attendance, income
            reason = empty string
            IF aggregate < 75 THEN reason = "aggregate below 75"
            ELSE IF lowest < 55 THEN reason = "subject minimum below 55"
            ELSE IF attendance < 80 THEN reason = "attendance below 80"
            ELSE IF income > 500000 THEN reason = "income above 500000"

            IF reason is empty THEN
                IF aggregate >= 90 THEN amount = 50000
                ELSE IF aggregate >= 85 THEN amount = 40000
                ELSE IF aggregate >= 80 THEN amount = 30000
                ELSE amount = 20000
                APPEND [name, roll, aggregate, lowest, attendance, amount]
                       TO eligible
            ELSE
                APPEND (name, reason) TO rejected
            END IF
        END FOR

        FOR i = 0 TO length(eligible) - 1 DO
            best = i
            FOR j = i + 1 TO length(eligible) - 1 DO
                COMPARE eligible[j] with eligible[best] in this order:
                aggregate, attendance, lowest mark, roll number
                IF eligible[j] is better THEN best = j
            END FOR
            SWAP eligible[i] and eligible[best]
        END FOR

        DISPLAY ranked eligible list with SELECTED / waitlist
        DISPLAY rejected list with reasons
        DISPLAY total scholarship amount
    END FOR
END
```
