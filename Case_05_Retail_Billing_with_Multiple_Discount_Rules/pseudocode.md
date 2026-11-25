# Pseudocode

```
BEGIN
    DISPLAY heading
    FOR EACH cart DO
        subtotal = 0, total_tax = 0
        DISPLAY invoice header
        FOR EACH product DO
            UNPACK INTO code, category, quantity, unit_price
            line_total = quantity * unit_price
            IF category = "Grocery" THEN tax_rate = 0.05
            ELSE IF category = "Clothing" THEN tax_rate = 0.12
            ELSE tax_rate = 0.18
            tax = line_total * tax_rate
            ADD line_total TO subtotal
            ADD tax TO total_tax
            DISPLAY product row
        END FOR
        IF subtotal > 5000 THEN discount = 10% of subtotal
        ELSE IF subtotal > 3000 THEN discount = 5% of subtotal
        ELSE discount = 0
        IF discount > 750 THEN discount = 750
        grand_total = subtotal - discount + total_tax
        DISPLAY subtotal, tax, discount and grand_total
    END FOR
END
```
