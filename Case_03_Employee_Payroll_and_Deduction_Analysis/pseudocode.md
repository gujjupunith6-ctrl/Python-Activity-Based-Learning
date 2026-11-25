# Pseudocode

```
BEGIN
    DISPLAY heading
    FOR EACH test set DO
        FOR EACH employee DO
            UNPACK employee INTO name, basic, allowance, hours, incentive
            IF hours > 20 THEN paid_hours = 20 ELSE paid_hours = hours
            overtime = paid_hours * 120
            gross = basic + allowance + overtime + incentive
            pf = basic * 0.12
            tax = 0
            IF gross > 25000 THEN tax = tax + min(gross - 25000, 15000) * 0.05
            IF gross > 40000 THEN tax = tax + min(gross - 40000, 20000) * 0.10
            IF gross > 60000 THEN tax = tax + (gross - 60000) * 0.15
            net = gross - pf - tax
            DISPLAY formatted salary statement
        END FOR
        DISPLAY total net payroll, average and highest net salary
    END FOR
END
```
