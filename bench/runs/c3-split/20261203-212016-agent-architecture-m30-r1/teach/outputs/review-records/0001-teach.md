# Review record: lesson 0001 (O3, 30 minutes)

Plan total word budget: 4,500. Section writers' reported words against budget:

| Section | Budget | Reported |
|---|---|---|
| 1 Opening and warm-up | 300 | 237 |
| 2 Overview map | 400 | 387 |
| 3 Tokens and the context window | 600 | 587 |
| 4 What is kept between steps | 600 | 579 |
| 5 Context rot | 550 | 534 |
| 6 Notes between sessions | 600 | 563 |
| 7 Retrieval | 650 | 612 |
| 8 Worked example | 450 | 445 |
| 9 Practice | 200 | 361 (solutions counted) |
| 10 Summary and go further | 150 | 160 |

The planner's first table was over budget; I used its recommended final split (see `drafts/0001-plan.md`). Python was not available to assemble the draft, so I assembled it by hand with the Write tool and moved the template CSS to `assets/lesson.css`.

## 1. lesson-facts-reviewer
- Top-3 chunks / 900 tokens cited to Anthropic, which actually passes the top 20: labelled as the example's assumption and noted the source's top-20 finding. Fixed.
- Memory tool: the model requests a view of `/memories`; the lesson's program-loaded record is a variant. Fixed in section 6.
- The three levers' order was the lesson's own: labelled as such. Fixed.
- Caching missing from cost claims: added one bullet in section 3 and "no caching" in the worked example; added the prompt-caching page as a source. Fixed.
- Output tokens in the worked example should be 210: fixed.
- Record size inconsistent (tens vs 150 tokens): reconciled in section 6. Fixed.
- 200,000-token threshold assumes that window; 5.7% to 2.9% is vendor-reported; 0.75 words per token varies by model: all qualified. The 5.7% to 2.9% figure was later removed (see 2).
- The source's "about 500 pages" implies about 400 tokens per page, against the lesson's 700: stated in section 3 and kept 700 as a deliberately generous assumption.

## 2. lesson-alignment-reviewer
- Too many new terms for the level: cut the memory-tool operations list and path-validation bullet, shortened caching to one bullet, removed the 5.7% to 2.9% statistic, merged the pre-loaded and just-in-time retrieval bullet into a pointer back to section 5. Fixed.
- Added a sentence saying each trace call is one API request. Fixed.
- Not changed: a per-section "serves your decision" line, the six analogies (each is the learner's kind of example and opens one idea), and the deadlock example (it suits a computer science student). Not done to hold the length at 30 minutes.
- Recall 2 treats an unchecked idea (quiz 0001 is ungraded): kept as the bridge to section 4.

## 3. lesson-pedagogy-reviewer
- Answer positions clustered at 2: reordered so positions are 2, 1, 3, 3, 1, 1, 2.
- Section 4 check was answerable by picking the largest number: rewrote it so the learner must compute the sizes.
- Weak distractors in the section 6 and 7 checks: replaced the greeting option, and equalised option lengths in section 7.
- Undefined terms: token, session and chunk are defined in section 2; system prompt and tool definitions in section 3; tokenizer, prompt, ranking and latency glossed. Fixed.

## 4. lesson-quality-reviewer
- Reading time 32.2 minutes (4,824 words), inside the 30-minute range.
- The practice label of 1 minute was too low: now 4 minutes; labels on sections 3, 5 and 6 each reduced by 1 so the total stays 30 (2+3+3+4+3+3+4+3+4+1).
