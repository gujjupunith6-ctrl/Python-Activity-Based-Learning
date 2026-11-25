# Pseudocode

```
BEGIN
    DISPLAY heading
    FOR EACH test set DO
        total_fare = 0, total_penalty = 0
        FOR EACH passenger DO
            UNPACK INTO name, age, class, distance, hours_left
            IF class = "SL" THEN rate = 0.50, reservation = 40
            ELSE IF class = "3A" THEN rate = 1.20, reservation = 60
            ELSE IF class = "2A" THEN rate = 1.80, reservation = 80
            ELSE rate = 3.00, reservation = 100
            base = distance * rate
            IF distance > 500 THEN base = base * 1.20
            ELSE IF distance > 100 THEN base = base * 1.10
            IF age < 12 THEN concession = 50% of base
            ELSE IF age >= 60 THEN concession = 30% of base
            ELSE concession = 0
            payable = base - concession + reservation
            IF hours_left > 48 THEN penalty = 5% of payable
            ELSE IF hours_left >= 12 THEN penalty = 25% of payable
            ELSE penalty = 50% of payable
            DISPLAY base, concession, payable, penalty, refund
            ADD payable TO total_fare, penalty TO total_penalty
        END FOR
        DISPLAY total_fare and total_penalty
    END FOR
END
```
