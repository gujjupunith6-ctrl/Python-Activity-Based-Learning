# Flowchart source

The same flowchart is also given as `flowchart.png`.

```
NODES
- s: Start (row 0, column 2, start)
- set: Store nested list / of student marks (row 1, column 2, process)
- row: Take next student / row (row 2, column 2, process)
- total: Find row total / and pass or fail (row 3, column 2, process)
- morer: More / students? (row 4, column 2, decision)
- col: Take next subject / column (row 5, column 2, process)
- avg: Find column / total and average (row 6, column 2, process)
- weak: Average / below 60? (row 7, column 2, decision)
- mark: Add to weak / subject list (row 8, column 0, process)
- sort: Sort rank list by / total then name (row 8, column 4, process)
- out: Print ranks and / weak subjects (row 9, column 2, process)
- e: Stop (row 10, column 2, end)

EDGES
- s -> set 
- set -> row 
- row -> total 
- total -> morer 
- morer -> row [Yes]
- morer -> col [No]
- col -> avg 
- avg -> weak 
- weak -> mark [Yes]
- weak -> sort [No]
- mark -> sort 
- sort -> out 
- out -> e 
```
