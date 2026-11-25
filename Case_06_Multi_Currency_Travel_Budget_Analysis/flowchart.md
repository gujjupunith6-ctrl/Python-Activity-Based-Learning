# Flowchart source

The same flowchart is also given as `flowchart.png`.

```
NODES
- s: Start (row 0, column 2, start)
- rate: Store exchange / rate tuples (row 1, column 2, process)
- exp: Unpack next / expense tuple (row 2, column 2, process)
- find: Find matching / currency rate (row 3, column 2, process)
- conv: Convert and add / 2% fee (row 4, column 2, process)
- group: Update category / parallel lists (row 5, column 2, process)
- more: More / expenses? (row 6, column 2, decision)
- max: Find largest / category (row 7, column 2, process)
- budget: Compare with / budget (row 8, column 2, decision)
- over: Print excess (row 9, column 0, process)
- under: Print balance (row 9, column 4, process)
- e: Stop (row 10, column 2, end)

EDGES
- s -> rate 
- rate -> exp 
- exp -> find 
- find -> conv 
- conv -> group 
- group -> more 
- more -> exp [Yes]
- more -> max [No]
- max -> budget 
- budget -> over [Over]
- budget -> under [Within]
- over -> e 
- under -> e 
```
