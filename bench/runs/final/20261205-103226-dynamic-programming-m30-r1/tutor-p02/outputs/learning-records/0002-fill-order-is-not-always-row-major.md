# Believes row-major order always works for bottom-up DP

John knows a bottom-up table must be filled in dependency order, but he concludes from this that row-major iteration always satisfies it.
It does not: the order must follow what the recurrence reads, for example by increasing length or diagonal for interval DP, or in reverse when cells depend on later rows or columns.
Later lessons on bottom-up implementation should have him derive the fill order from the recurrence's dependencies, not default to nested loops.

**Evidence:** Stated in chat, restating the assumption already noted after the first session.

**Implications:** Use at least one example whose dependencies break row-major order, and have him find the correct order himself.
