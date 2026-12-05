# Review record: lesson 0001, context-and-memory (O3, 30 minutes)

## Length

- Plan word budget: 4,500 (labels fixed from 29 to 30 minutes by the teacher; see `drafts/0001-plan.md`).
- Section writers, words reported against budget: 01 warm-up 184 of 200 (the header was written by the teacher); 02 368 of 450; 03 589 of 650; 04 688 of 700; 05 503 of 500; 06 458 of 500; 07 486 of 500; 08 406 of 450; 09 312 of 300; 10 147 of 150.
- Quality reviewer counted 4,589 visible words in the draft (30.6 minutes), inside the 2,700 to 6,750 range. Edits after that review changed only the time labels.

## Facts reviewer

- Token-counting endpoint is an estimate, not exact: changed the text and a practice answer to "a close estimate; the response reports actual usage".
- The 4 characters / 0.75 word rule has no source: labelled it a common rule of thumb, and noted newer tokenizers may produce more tokens.
- Cost claims ignored prompt caching: added a gloss and a caveat in sections 4 and 7 (cached prefixes are cheaper but still occupy the window); added the post's own caching remark and that it dates from 2024.
- 150,000-token manuals leave under 50,000 tokens for everything else: added to section 7's distractor and answer.
- Section 3 tally mixed one call with a whole request: relabelled it as a single model call and noted the search call is left out.
- Section 8 "costs 14,410 tokens" and the undefined 20,000 budget: now "uses 14,410 (input plus output, priced differently)" and the budget counts input plus output.
- Window sizes dated: added "as of late 2026, depending on the model".
- Not changed: the optional note that tool-result clearing is a separate feature from compaction (reworded the bullet so clearing is no longer called a form of compaction).

## Alignment reviewer

- Too many new terms: defined system prompt and tool definitions at first use; replaced "sampled" and trimmed the "extended thinking" quote; cut vectors and BM25 to one plain sentence each.
- Not changed: "Two ways to trigger retrieval" and the clearing/compaction options stay, because the objective names retrieval and what is kept between steps and the sources treat them together; the "A later lesson covers..." pointers stay for the same reason (they set expectations on scope). The "decision served" lines for sections 3, 5 and 7 were not added; the section openers already state the decision.
- Not changed: the textbook-chapter example (the learner is a student and the example leads into the manual case) and the two analogy sets in section 2 (the kitchen analogy is the learner's housework example from PREFERENCES.md).

## Pedagogy reviewer

- Answer positions were varied (2, 3, 2, 4, 1, 3, 3); left as is.
- Guessable options: rewrote two distractors in section 5, one in section 6, one in section 7 and one in section 2 so each is a believable error.
- Context window defined twice: section 2 now points to the size limit in section 3, which holds the single definition.
- Added a plain gloss for "token" in the mission box, for prompt caching, and examples for context rot and compaction in section 5.
- Not changed: "tokenizers", "source of truth" and "lightweight identifiers" were left; the first is now inside a hedged sentence, the others are in a quoted source phrase or a clear context.

## Quality reviewer

- Reading time 30.6 minutes: no change.
- Practice label too low: set Practice to 4 minutes, Overview to 2 and Summary to 1, so the labels still total 30.
