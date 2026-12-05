# Review record: lesson 0001, context and memory (O3, 10 minutes)

## Length
- Plan's total word budget: 1,500.
- Section writers' reported words against budget: s1 148/150, s2 287/300, s3 217/225, s4 311/300, s5 223/225, s6 175/175, s7 129/125 (total 1,490).
- Assembled draft after revisions: 1,618 words by the quality reviewer's count (10.8 minutes).

## lesson-facts-reviewer
- Quote "diminishing returns" lacked "marginal": fixed.
- Worked example said the passage is dropped after the answer, contradicting the lesson's own claim that tool results stay in the window; also "one fact" vs a two-part note: fixed (passage stays until session end; "one note").
- "Paid for again on every step" ignored prompt caching: reworded to "counted again", with a caching caveat and a note that cached tokens still fill the window.
- The 200,000-token rule was unattributed and ignored the rest of the window: attributed to Anthropic, with a note that window sizes vary and the window holds other content.
- 300 pages is about 120,000 tokens by the lesson's own conversion, so it would fit: the example now says the manual "may fit" but is re-sent every step and buries the needed paragraph.

## lesson-alignment-reviewer
- Too many new terms and quoted definitions ("sampling"): replaced with plain definitions of context and context window; added a sentence tying tokens to price; stated plainly that each step is a separate call that re-sends the context.
- Removed the "clears old tool results" aside from the worked example; shortened compaction to one remedy with an example; merged the up-front/tool-call retrieval bullets into one.
- Training-status case preferred over name/preference: the section 4 check now uses CNC router safety training.
- Not changed: a "Decision:" line per section, and moving the Anthropic quotes entirely to Go further. The lesson is short, the sources are cited inline as the lesson guide requires, and the mission's out-of-scope item is comparing companies, which the lesson does not do.

## lesson-pedagogy-reviewer
- Correct answers sat at position 2 in two of three checks: the CNC check's correct option moved to position 1 (positions now 2, 1, 3).
- Weak distractors: the CNC and soldering-guide checks were rewritten with believable wrong options, and the "simplest" cue was removed from the soldering stem.
- Undefined terms glossed: caching, system prompt, chunk, set of manuals (for knowledge base), "saved" for "persisted"; the vocabulary now reads keep, save, drop and retrieve throughout.
- Example-before-abstraction: added a compaction example. Not changed: reordering the sections to put every example first, and replacing "[passage text]" with a real focus setting. The lesson's facts must come from a source, and none gives a focus setting.

## lesson-quality-reviewer
- 1,618 words, 10.8 minutes, inside the bench range (0.6 to 1.5 times 10). Labels sum to 10 minutes. No findings; no changes.
