# Review record: lesson 0001, context and memory in an agent (O3, 60 minutes)

## Plan and section words

Plan total word budget: 9,000. Plan labels summed to 60 minutes.

| Section | Budget | Reported by writer |
|---|---|---|
| 1 Opening and warm-up | 600 | 563 |
| 2 Overview map | 750 | 668 |
| 3 Context window | 850 | 771 |
| 4 Between steps | 800 | 722 |
| 5 Finite resource | 850 | 867 |
| 6 Managing a long run | 850 | 805 |
| 7 Notes as memory | 850 | 789 |
| 8 Retrieval | 850 | 763 |
| 9 Worked example | 900 | 874 |
| 10 Practice | 1,000 | 926 |
| 11 Summary and go further | 700 | 662 |

The sections total 8,410 words against 9,000; the assembled draft counted 8,588 words (57.3 minutes), inside the bench range.
Assembly was by hand with the Write tool, because the shell would not run a concatenation. The table of contents and the script came from the template.

## lesson-facts-reviewer

1. A quotation in section 3 was not verbatim. Changed: replaced it with a plain paraphrase and a citation, which also served the alignment review.
2. Cost claims ignored prompt caching. Changed: added a definition and a caveat in section 4 and a pointer in section 8, and softened "lower threshold" to "likely lower".
3. Limits did not say that the reply also counts. Changed: the section 4 note says so.
4. The Task C budget was ambiguous (per request or per call), and the 15-step claim failed if per request. Changed: the budget is now per model call (input plus reply) in the scenario, the solution and the last sentence.
5. Window sizes are dated. Changed: "at the time of writing".

## lesson-alignment-reviewer

1. Too many new terms and API detail (`messages`, `/memories`, RAG quote). Changed: cut the `messages` quote, the `/memories` line and the RAG quote (paraphrased). Not changed: the 400-error line and `tool_result` stay as short supports for "the window is a hard limit".
2. Claude Code hybrid was product detail. Changed: reduced to one sentence.
3. Section 9 contradicted sections 2 and 7 on where training status lives. Changed: an aside says which design applies when, and the "no new ideas" claim now names the one new idea.
4. Too many parallel analogies, and the hike example is not the learner's setting. Not changed: the analogies match the learner's stated preference for housework and outdoor examples, and a rewrite would cost more than it gains. The Pokémon example stays because it is the source's own illustration of notes.
5. Section 7's storage and access aside touches deployment. Not changed: it is one sentence and says the commands come later.
6. A "Serves:" line in each section. Not changed: each section's opening line already names the decision it serves.

## lesson-pedagogy-reviewer

1. Answer positions clustered on position 3. Changed: the correct option now sits in position 1 for sections 2 and 6, position 2 for sections 3, 4 and 7, position 3 for section 5, and position 4 for section 8.
2. Guessable options in sections 6, 7, 8 and partly 5 and 3. Changed: replaced the extreme distractors in sections 6, 7 and 8 with plausible ones. Not changed: section 5's options (the manual is the only large item by design) and section 3's.
3. Undefined terms: "token" in the warm-up, "prompt caching", "session". Changed: a parenthetical for token in the warm-up and a definition of prompt caching in section 4. Not changed: "session" is defined in section 7 and its early use is plain.
4. Example before abstraction: no finding.

## lesson-quality-reviewer

1. Reading time: 57.3 minutes against 60, in range. No change.
2. Section labels summed to 62 minutes. Changed: warm-up label 4 to 3 and summary label 5 to 4, so the labels sum to 60.
3. Each label fits its section. No finding.

## Quiz

Quiz 0002 and key 0002 hold five items on O3 (three multiple-choice, one numeric, one short). None repeats a practice question. The key has no `distractors`, because the key guard blocked reading existing keys and so the existing misconception ids could not be checked.
