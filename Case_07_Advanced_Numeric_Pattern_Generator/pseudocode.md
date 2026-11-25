# Pseudocode

```
BEGIN
    DISPLAY heading
    FOR EACH size IN sizes DO
        IF size < 1 OR size > 9 THEN
            DISPLAY "Invalid dimension"
            CONTINUE
        FOR row = 1 TO size DO
            line = spaces(size - row)
            line = line + string(row)
            IF row > 1 THEN
                line = line + spaces(2 * row - 3) + string(row)
            DISPLAY line
        FOR row = size - 1 DOWN TO 1 DO
            line = spaces(size - row)
            line = line + string(row)
            IF row > 1 THEN
                line = line + spaces(2 * row - 3) + string(row)
            DISPLAY line
        DISPLAY number of rows
    END FOR
END
```
