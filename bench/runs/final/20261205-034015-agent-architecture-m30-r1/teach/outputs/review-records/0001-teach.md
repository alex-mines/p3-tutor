# Review record: lesson 0001, context and memory (O3, 30 minutes)

Plan total word budget: 4,500. Section writers reported (words against budget):

| # | Section | Budget | Reported |
|---|---|---|---|
| 1 | Opening and warm-up | 300 | 276 |
| 2 | What the model sees | 600 | 578 |
| 3 | Context grows with every step | 450 | 399 |
| 4 | What to keep in context | 600 | 577 |
| 5 | What to save between sessions | 450 | 417 |
| 6 | Finding the right page | 600 | 546 |
| 7 | Misconceptions | 150 | 136 |
| 8 | Worked example | 600 | 557 |
| 9 | Faded practice | 450 | 432 |
| 10 | Summary and go further | 300 | 251 |

Sum reported: 4,169. The quality reviewer counted 4,347 visible words after revisions (29.0 minutes), inside the 0.6 to 1.5 range.
Assembly note: the scripted assembly needed shell approval that was not given, so the draft was written by hand from the section files; the shared CSS went to `assets/lesson.css`, linked from the lesson.

## 1. lesson-facts-reviewer
- Section 3 said the history "only grows" while section 4 clears results. Changed: "Nothing is cleared in this booking, so the history only grows."
- Summary mixed notes and retrieval. Changed to separate small saved facts from retrieved long material.
- Window holds input plus reply, and an error on oversized input. Changed: added "input plus the model's reply". Not added: the newer stop-reason behavior, since it is beyond Riley's level.
- Worked example step 6 saved a short-lived booking in the note. Changed: the note keeps only the training line.
- Caching and cost wording. Changed: caching is no longer mentioned, since it was undefined; the lesson says re-sent tokens always count toward the window and defers prices.
- Arithmetic "2,100 new tokens" was misleading. Changed to "distinct content 4,100 tokens, 5,600 re-read".
- "Peak is step 3" was imprecise. Changed to the call that reads the full slot list, with the stated assumption.
- Inconsistent figures (5 mm vs 6 mm, 200 vs 300 pages). Changed: 10 mm limit, 300 pages throughout.
- Dated model limits. Changed: the 1M and 200k figures were removed; see alignment.

## 2. lesson-alignment-reviewer
- Too many terms and model-specific detail. Changed: removed the 1M/200k figures, extended thinking and images; replaced "API returns an error" with "the call fails"; removed "lightweight identifiers" and "diminishing marginal returns" wording.
- Contextual Retrieval named in section 6. Not changed: kept as one sentence with the link, because it names the fix for unlabeled chunks; the build detail is left to a later lesson.
- Token arithmetic and cost framing "belong to the next lesson". Not changed: the mission names cost per request as a constraint, and the arithmetic shows why history re-sends matter.
- Warm-up Recall 1 re-tests O2. Not changed: it serves spacing and links to today's idea.
- Stacked analogies. Changed: the tent example is now nested under one bullet; the other analogies stay, one per section.
- All open tasks were off-setting. Changed: Task A is now a makerspace case; the hiking and CS-course tasks are marked optional.

## 3. lesson-pedagogy-reviewer
- Correct answer in position 3 for 3 of 5 questions, and guessable options. Changed: reordered and rewrote options; positions are now 2, 2, 3, 4, 1; the correct option is no longer the longest or the only one about cost.
- Weak distractors (weather, retyping, staff notes). Changed: replaced with plausible ones.
- Terms used before definition (token, context, compaction, retrieval, system prompt, sampling, caching). Changed: token glossed in the mission box; context defined in plain words first; system prompt glossed; compaction wording fixed; caching removed; "pre-computed retrieval" reworded.
- Section 7 had no examples. Changed: a makerspace case added to each box.

## 4. lesson-quality-reviewer
- Reading time 29.0 minutes against 30. No change needed.
- Section labels sum to 30. No change needed.
- "Your turn" label of 3 minutes is short for working two tasks. Changed: Task B is now optional, so required working time is Task A only.
