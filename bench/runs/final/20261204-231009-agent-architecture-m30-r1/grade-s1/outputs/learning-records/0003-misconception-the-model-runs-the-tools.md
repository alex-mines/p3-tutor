# Open misconception M4: the model runs the tools itself

Riley believes the model itself reads the booking system and runs the tools, rather than outputting a request that the program carries out.
As a result, Riley counts the whole multi-tool request as one model call instead of one call per step, which matters for the cost-per-request budget.

**Evidence:** Quiz 0001, submission s1, items q2 and q4 (both wrong, M4).

**Implications:** Teach the split between the model's output (a tool request) and the program's action (running the tool), and that every step is a separate model call. Re-check with a trace of one request before moving on to context and cost.
