# Open misconception M6: a looping agent will eventually succeed, so no step limit is needed

Riley chose to let a stuck agent run longer, which shows a belief that more iterations alone lead to success.
This steers the next lessons: the loop needs a stop that does not depend on the model, and it matters for the small model budget because every extra step costs tokens.

**Evidence:** quiz 0001, submission s2, item q3.

**Implications:** Teach stopping conditions (step limit, repeated-action check, a report of progress so far) with a cost example before moving on. Not yet corrected.
