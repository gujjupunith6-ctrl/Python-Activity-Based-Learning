# Flowchart source

The same flowchart is also given as `flowchart.png`.

```
NODES
- s: Start (row 0, column 2, start)
- r: Read applicants / and quota (row 1, column 2, process)
- c: All four / conditions / passed? (row 2, column 2, decision)
- rej: Record / rejection reason (row 3, column 0, process)
- amt: Fix amount from / aggregate slab (row 3, column 4, process)
- add: Add to / eligible list (row 4, column 4, process)
- more: More / applicants? (row 5, column 4, decision)
- sort: Selection sort by / aggregate, attendance, / subject, roll (row 6, column 2, process)
- award: Award top N / and show totals (row 7, column 2, process)
- e: Stop (row 8, column 2, end)

EDGES
- s -> r 
- r -> c 
- c -> rej [No]
- c -> amt [Yes]
- amt -> add 
- add -> more 
- rej -> more 
- more -> c [Yes]
- more -> sort [No]
- sort -> award 
- award -> e 
```
