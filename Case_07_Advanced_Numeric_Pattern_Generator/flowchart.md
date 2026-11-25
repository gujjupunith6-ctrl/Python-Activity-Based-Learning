# Flowchart source

The same flowchart is also given as `flowchart.png`.

```
NODES
- s: Start (row 0, column 2, start)
- size: Read next / size (row 1, column 2, process)
- valid: Size between / 1 and 9? (row 2, column 2, decision)
- error: Print invalid / dimension (row 3, column 0, process)
- up: Upper half: / row = 1 to size (row 3, column 4, process)
- gap: Print leading / gaps and number (row 4, column 4, process)
- inner: Print inner gaps / and number again (row 5, column 4, process)
- down: Lower half in / reverse order (row 6, column 4, process)
- rows: Print rows / count (row 7, column 2, process)
- more: More sizes? (row 8, column 2, decision)
- e: Stop (row 9, column 2, end)

EDGES
- s -> size 
- size -> valid 
- valid -> error [No]
- valid -> up [Yes]
- up -> gap 
- gap -> inner 
- inner -> down 
- down -> rows 
- error -> more 
- rows -> more 
- more -> size [Yes]
- more -> e [No]
```
