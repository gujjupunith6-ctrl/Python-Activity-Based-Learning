# Flowchart source

The same flowchart is also given as `flowchart.png`.

```
NODES
- s: Start (row 0, column 2, start)
- p: Take next / password (row 1, column 2, process)
- len: Length at / least 8? (row 2, column 2, decision)
- chars: Scan characters / and set flags (row 3, column 2, process)
- flags: All four / character types? (row 4, column 2, decision)
- rep: Three equal / characters in a row? (row 5, column 2, decision)
- ban: Prohibited / word present? (row 6, column 2, decision)
- err: Add reason to / errors list (row 7, column 0, process)
- ok: Print VALID (row 7, column 4, process)
- more: More / passwords? (row 8, column 2, decision)
- e: Stop (row 9, column 2, end)

EDGES
- s -> p 
- p -> len 
- len -> err [No]
- len -> chars [Yes]
- chars -> flags 
- flags -> err [No]
- flags -> rep [Yes]
- rep -> err [Yes]
- rep -> ban [No]
- ban -> err [Yes]
- ban -> ok [No]
- err -> more 
- ok -> more 
- more -> p [Yes]
- more -> e [No]
```
