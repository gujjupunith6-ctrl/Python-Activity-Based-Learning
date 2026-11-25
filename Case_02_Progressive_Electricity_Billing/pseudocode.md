# Pseudocode

```
BEGIN
    DISPLAY heading
    FOR EACH household IN households DO
        UNPACK household INTO family, months
        DISPLAY table header
        previous_bill = 0
        FOR EACH reading IN months DO
            UNPACK reading INTO month, units
            remaining = units, charge = 0
            charge = charge + min(remaining, 100) * 3
            remaining = remaining - min(remaining, 100)
            IF remaining > 0 THEN
                charge = charge + min(remaining, 100) * 5
                remaining = remaining - min(remaining, 100)
            END IF
            IF remaining > 0 THEN
                charge = charge + min(remaining, 200) * 7
                remaining = remaining - min(remaining, 200)
            END IF
            IF remaining > 0 THEN charge = charge + remaining * 9
            surcharge = 5% of charge IF units > 300 OTHERWISE 0
            rebate = 50 IF units <= 100 OTHERWISE 0
            net = charge + 50 + surcharge - rebate
            DISPLAY month, units, charge, net
            IF net is more than 20% greater than previous_bill THEN
                DISPLAY "unusual increase"
            END IF
            previous_bill = net
        END FOR
        DISPLAY total bill for all months
    END FOR
END
```
