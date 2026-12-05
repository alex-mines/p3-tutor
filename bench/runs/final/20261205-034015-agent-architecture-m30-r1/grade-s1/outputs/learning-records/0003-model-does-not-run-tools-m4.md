# Misconception M4: Riley thinks the model runs the tools itself

Riley believes the model reaches into the booking system and runs the tools, so a request with three tools looks like one model call.
In fact the model only writes a request, the program runs the tool, and each step is a separate model call.
The next lesson should address this before it builds on what the model sees at each step.

**Evidence:** Quiz 0001, submission s1, items q2 and q4, both wrong and both showing M4. Items q1 and q3 were correct, so the loop's shape and its stopping condition are understood.

**Implications:** This is the gap record 0002 left open. Context and memory depend on it, because the context is what the program sends on each call. Not yet corrected; submission s2 of the same quiz is still ungraded.
