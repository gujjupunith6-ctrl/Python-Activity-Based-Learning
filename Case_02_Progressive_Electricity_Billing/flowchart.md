# Flowchart source

The same flowchart is also given as `flowchart.png`.

```
NODES
- s: Start (row 0, column 2, start)
- h: Pick next / household (row 1, column 2, process)
- m: Pick next month / and units (row 2, column 2, process)
- slab: Calculate charge / slab by slab (row 3, column 2, process)
- extra: Add fixed charge, / surcharge or rebate (row 4, column 2, process)
- cmp: Bill increase / over 20%? (row 5, column 2, decision)
- alert: Print unusual / increase alert (row 6, column 0, process)
- next: More months? (row 6, column 4, decision)
- total: Print total bill / for the household (row 7, column 2, process)
- moreh: More / households? (row 8, column 2, decision)
- e: Stop (row 9, column 2, end)

EDGES
- s -> h 
- h -> m 
- m -> slab 
- slab -> extra 
- extra -> cmp 
- cmp -> alert [Yes]
- cmp -> next [No]
- alert -> next 
- next -> m [Yes]
- next -> total [No]
- total -> moreh 
- moreh -> h [Yes]
- moreh -> e [No]
```
