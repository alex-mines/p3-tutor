# Riley knows the shape of a tool call but still mixes up who runs the tool and how a loop ends

On the second attempt at quiz 0001 (s2), Riley identified the agent loop (q1), saw that the model outputs a request naming a tool and its arguments (q2), and explained that the tool result goes back as the next input (q5).
Two open issues: Riley still says the model runs the tools itself (M4, in q4's reasoning, though the count of 4 was right), and still believes an agent left to run will eventually fix a bug, with no need for a stopping condition (M6, q3).
Tool selection from descriptions is incomplete: Riley named only the tool's name (q6), though the first attempt (s1) listed name and description.

**Evidence:** quiz 0001, submission s2, items q2, q3, q4, q5, q6. The s1 attempt had M4 in q2 and q4 and a false claim in q6 that the model remembers earlier sessions; q2 is now fixed, q4 only in the answer, not the reasoning.

**Implications:** Before building on context and memory, check M4 and M6 again with a new task, such as marking who acts at each step of a loop and where it stops. The q6 slip suggests the descriptions are not yet fully held.
