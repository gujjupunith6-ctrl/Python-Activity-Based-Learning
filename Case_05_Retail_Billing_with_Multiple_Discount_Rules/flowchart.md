# Flowchart source

The same flowchart is also given as `flowchart.png`.

```
NODES
- s: Start (row 0, column 2, start)
- cart: Pick next cart (row 1, column 2, process)
- prod: Unpack next / product tuple (row 2, column 2, process)
- tax: Choose tax rate / from category (row 3, column 2, process)
- add: Add line total / and tax (row 4, column 2, process)
- more: More products? (row 5, column 2, decision)
- disc: Find discount / and cap at 750 (row 6, column 2, process)
- total: Print grand / total (row 7, column 2, process)
- morec: More carts? (row 8, column 2, decision)
- e: Stop (row 9, column 2, end)

EDGES
- s -> cart 
- cart -> prod 
- prod -> tax 
- tax -> add 
- add -> more 
- more -> prod [Yes]
- more -> disc [No]
- disc -> total 
- total -> morec 
- morec -> cart [Yes]
- morec -> e [No]
```
