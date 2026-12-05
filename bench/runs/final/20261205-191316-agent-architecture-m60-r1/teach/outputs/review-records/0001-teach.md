# Review record: lesson 0001, O3 context and memory

## Length
- Plan total: 9,000 words (60 minutes). Section writers reported: 405, 422, 510, 717, 656, 520, 683, 657, 780, 574, 996, 935, 344 = 8,199 words, against budgets of 450, 450, 600, 750, 750, 600, 750, 750, 750, 600, 1,050, 1,050 and 450.
- Sections 3, 5, 6, 8, 12 and 13 came in more than 10% under budget (writers had one revision each). The quality reviewer counted 8,514 visible words for the draft (56.8 minutes), inside the 0.6 to 1.5 band.

## Facts reviewer
1. Section 3 said the window is what the model "can read"; the source includes the reply. Changed to "read and write (input plus its own reply)".
2. Cost statements ignored prompt caching. Added a line in section 3 and in section 8 (caching lowers price, up to 90% per the source, but tokens still count). Left the worked example uncached, stated as a simplification.
3. Figure 5 compared input only with the limit. Added "input only; the reply counts too".
4. Exercise 1 had no user-message size. Added "assume 30 tokens". Fixed the "cuts 34,000 to 1,200 once" row.
5. 3.5 characters per token is the pre-4.7 figure, and the 200,000-token rule dates from 2024 when windows were smaller. Added notes in sections 3 and 8; did not rescale every figure.

## Alignment reviewer
- Applied: merged the duplicate tokenizer bullets in section 3; shortened the memory-tool security lines in section 7 to one sentence; reduced the compaction beta mention in section 10 to a clause; added a note that tool names in the worked example are placeholders.
- Not applied: cutting the 16-call extrapolation, design changes (b) and (c), just-in-time retrieval, the top-20 result and the reverse estimate. The lesson was already under its word budget, and each is a short, sourced item the learner can skip; the cuts would have moved it further under 60 minutes.

## Pedagogy reviewer
- Rebalanced answer positions: now position 1 in three questions, 2 in three, 3 in two, 4 in one (the 3,3,3 run is gone).
- Replaced implausible distractors in sections 4, 9 and 10; reworded the section 2 distractor.
- Defined weights, tokenizer, extended thinking, prompt, knowledge base, client-side and context pollution at first use; removed "recall and precision".
- Added a concrete token-splitting example to section 3.
- Not applied: replacing the section 5 "which call" question with a cost question (kept; it tests reading the figure and the per-call limit), and glossing "retrieval" and "chunks" at their earlier uses in sections 5 and 11 (they are defined in sections 8 and 9, which the text points to).

## Quality reviewer
- Reading time 56.8 minutes against 60; labels sum to 60. The Exercises label (7 min) is shorter than the time three tasks take; added a sentence saying the 7 minutes cover reading and starting, with the rest done after the lesson.

## Process note
- Final lesson written with the Write tool to `lessons/0001-context-and-memory.html` after the revisions above. The word-count script could not be run in this session, so lengths are from the writers' and the quality reviewer's counts.
