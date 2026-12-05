# The model only requests a tool call; the program runs it and feeds the result back

Riley can say that, at a tool call, the model outputs a request naming the tool and its arguments, and that the program then returns the result as the next input so the model can decide its next step.
Later lessons on context can build on this: each tool result becomes part of the text the model is given.

**Evidence:** quiz 0001, submission s2, items q1, q2 and q5.

**Implications:** The understanding is not yet stable. In q4 the same submission explained the count of model calls as if the model ran the tools itself (M4), so check it again in the next quiz.
