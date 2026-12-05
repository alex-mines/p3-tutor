# Misconception M1: John does not yet separate top-down from bottom-up evaluation order

On quiz 0001 John picked the claim that only bottom-up reaches the base cases first, which fits his earlier habit of picturing top-down as computing the top answer first.
Next lessons should have him trace a top-down call tree so he sees base cases are reached first there too, and that the two approaches differ in how and when values are stored and reused.

**Evidence:** quiz 0001, submission s1, item q1 (wrong, M1).

**Implications:** Pair this with the open belief that tables are always filled row by row. Use a traced example before any new abstraction.
