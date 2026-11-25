# Pseudocode

```
BEGIN
    DISPLAY heading
    rates = list of (currency, rate) tuples
    FOR EACH test set DO
        category_names = empty list, category_totals = empty list
        grand_total = 0
        FOR EACH expense DO
            UNPACK expense INTO category, amount, currency
            rate = 0
            FOR EACH (code, value) IN rates DO
                IF code = currency THEN rate = value
            converted = amount * rate
            fee = converted * 0.02
            with_fee = converted + fee
            ADD with_fee TO grand_total
            IF category is already in category_names THEN
                ADD with_fee TO matching category total
            ELSE
                APPEND category AND with_fee to the parallel lists
            DISPLAY expense row
        END FOR
        Find largest category total
        IF grand_total <= budget THEN DISPLAY balance
        ELSE DISPLAY excess
        DISPLAY largest category
    END FOR
END
```
