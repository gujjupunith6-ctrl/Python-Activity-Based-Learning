# Pseudocode

```
BEGIN
    DISPLAY heading
    prohibited = ["admin", "123", "pass"]
    special_characters = "!@#$%"
    FOR EACH test set DO
        valid_count = 0
        FOR EACH password DO
            errors = empty list
            IF length(password) < 8 THEN add "length is less than 8"
            has_upper = false, has_lower = false
            has_digit = false, has_special = false
            FOR EACH character IN password DO
                IF character between "A" and "Z" THEN has_upper = true
                IF character between "a" and "z" THEN has_lower = true
                IF character between "0" and "9" THEN has_digit = true
                IF character IN special_characters THEN has_special = true
            IF NOT has_upper THEN add "no capital letter"
            IF NOT has_lower THEN add "no small letter"
            IF NOT has_digit THEN add "no digit"
            IF NOT has_special THEN add "no special character"
            Check three consecutive equal characters using a run counter
            FOR EACH word IN prohibited DO
                IF word IN password THEN add "contains prohibited text"
            IF errors is empty THEN DISPLAY VALID
            ELSE DISPLAY each error
        END FOR
        DISPLAY summary
    END FOR
END
```
