# Flowchart source

The same flowchart is also given as `flowchart.png`.

```
NODES
- s: Start (row 0, column 2, start)
- p: Unpack passenger / tuple (row 1, column 2, process)
- cls: Select rate and / reservation fee (row 2, column 2, process)
- dist: Add distance / surcharge (row 3, column 2, process)
- age: Age below 12 / or 60 plus? (row 4, column 2, decision)
- conc: Apply 50% or / 30% concession (row 5, column 0, process)
- none: No concession (row 5, column 4, process)
- pay: Payable = base - / concession + fee (row 6, column 2, process)
- pen: Choose penalty / slab by hours (row 7, column 2, process)
- out: Print fare and / refund details (row 8, column 2, process)
- more: More / passengers? (row 9, column 2, decision)
- e: Stop (row 10, column 2, end)

EDGES
- s -> p 
- p -> cls 
- cls -> dist 
- dist -> age 
- age -> conc [Yes]
- age -> none [No]
- conc -> pay 
- none -> pay 
- pay -> pen 
- pen -> out 
- out -> more 
- more -> p [Yes]
- more -> e [No]
```
