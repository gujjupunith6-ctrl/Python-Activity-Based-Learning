# Flowchart source

The same flowchart is also given as `flowchart.png`.

```
NODES
- s: Start (row 0, column 2, start)
- v: Store valid courses / and banned pairs (row 1, column 2, process)
- reg: Unpack next / registration (row 2, column 2, process)
- course: Check course codes / and duplicates (row 3, column 2, process)
- pair: Check banned / pairs (row 4, column 2, process)
- limit: Course count and / roll number valid? (row 5, column 2, decision)
- bad: Add reasons to / problems list (row 6, column 0, process)
- good: Mark as / valid (row 6, column 4, process)
- more: More / records? (row 7, column 2, decision)
- out: Print valid and / invalid lists (row 8, column 2, process)
- e: Stop (row 9, column 2, end)

EDGES
- s -> v 
- v -> reg 
- reg -> course 
- course -> pair 
- pair -> limit 
- limit -> bad [No]
- limit -> good [Yes]
- bad -> more 
- good -> more 
- more -> reg [Yes]
- more -> out [No]
- out -> e 
```
