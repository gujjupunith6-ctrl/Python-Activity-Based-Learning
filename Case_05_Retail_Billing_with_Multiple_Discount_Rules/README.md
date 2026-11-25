# Retail Billing with Multiple Discount Rules

**Name:** Gujju Punith Venkat Reddy  
**Roll number:** 26000509  
**Case study:** 5 (from the activity sheet, case 7)  
**Topics used:** lists, tuples, unpacking, loops, conditions, string alignment, arithmetic operators

## Problem statement

A retail shop sells products from different categories and each category has
its own tax rate. A discount is given on the pre-tax bill when the purchase crosses a
threshold, but the discount cannot go beyond a fixed maximum. The program prepares an
itemized invoice showing line totals, tax, discount and the final amount to be paid.

## Objectives

- To store product records as tuples and unpack them in a billing loop.
- To apply different tax rates for grocery, clothing and electronics.
- To give a threshold discount with an upper limit.
- To print an aligned itemized invoice.
- To calculate the grand total correctly after tax and discount.

## Assumptions

- Tax rates are Grocery 5%, Clothing 12% and Electronics 18%.
- Discount is 10% when the pre-tax bill is above Rs. 5000 and 5% when it is above Rs. 3000.
- The maximum discount allowed is Rs. 750.
- Discount is calculated on the pre-tax subtotal and tax is charged on the full line total.
- Each cart contains at least one item tuple.

## Concepts used

lists, tuples, unpacking, loops, conditions, string alignment, arithmetic operators

## Files in this folder

- `main.py` - complete Python program with the test data
- `algorithm.md` - step-by-step algorithm
- `flowchart.md` - flowchart source
- `flowchart.png` - flowchart image
- `pseudocode.md` - pseudocode
- `test_cases.md` - the test cases and expected results
- `output.txt` - output of the program
- `output_screenshot*.png` - screenshots of the output
- `conclusion.md` - conclusion

## How to run

Open a terminal in this folder and type:

    python3 main.py

The program uses fixed sample data, so no keyboard input is needed.

## Conclusion

The invoice program calculated line totals, category taxes and discounts
without any difficulty. The maximum concession rule was the important part because it
prevents a very large discount on costly items. String alignment helped me present the bill
in a shop-like format. The program can be extended by adding more categories to the tax
conditions.
