# Test cases

## Test case 1

**Input data:** College@2026, student123, Short1!, Punith@@Red, Strong#Pass9.

**Expected result:** College@2026 and Strong#Pass9 are valid. student123 fails special character and contains 123. Short1! fails only the length rule and Punith@@Red fails only the digit rule.

**Actual result:** Program run saved in `output.txt` and shown in the output screenshot(s).

## Test case 2

**Input data:** adminPanel1!, Aa1!bbbb, NoDigitsHere, 12345678, Vijay@2600.

**Expected result:** Vijay@2600 is valid. The others fail due to prohibited text, repeated characters, missing digit or missing capital letter.

**Actual result:** Program run saved in `output.txt` and shown in the output screenshot(s).
