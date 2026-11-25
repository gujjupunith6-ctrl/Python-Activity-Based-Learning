# Flowchart source

The same flowchart is also given as `flowchart.png`.

```
NODES
- s: Start (row 0, column 2, start)
- read: Unpack employee / record (row 1, column 2, process)
- ot: Overtime hours / more than 20? (row 2, column 2, decision)
- cap: Use 20 hours (row 3, column 0, process)
- gross: Calculate gross / salary (row 3, column 4, process)
- tax: Calculate PF and / slab-wise tax (row 4, column 2, process)
- net: Net = gross - / deductions (row 5, column 2, process)
- print: Print salary / statement (row 6, column 2, process)
- more: More / employees? (row 7, column 2, decision)
- sum: Print payroll / summary (row 8, column 2, process)
- e: Stop (row 9, column 2, end)

EDGES
- s -> read 
- read -> ot 
- ot -> cap [Yes]
- ot -> gross [No]
- cap -> gross 
- gross -> tax 
- tax -> net 
- net -> print 
- print -> more 
- more -> read [Yes]
- more -> sum [No]
- sum -> e 
```
