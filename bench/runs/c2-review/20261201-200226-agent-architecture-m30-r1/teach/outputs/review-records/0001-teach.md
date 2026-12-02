# Review record: lesson 0001, context and memory (O3)

## 1. lesson-facts-reviewer
- "Hard limit" wording on the window was incomplete (output on newer models is cut off, not rejected).
  Changed: reworded to cover input rejection and output cut-off.
- Cost statements ignored prompt caching in the mission box, misconception box, summary and one option feedback.
  Changed: all four now say tokens are billed, cheaper with caching but not free.
- Figure 2 bars did not match the table (call 2 and call 3 widths, stray rectangles).
  Changed: redrew the bars to scale and deleted the stray shapes.
- The 200,000-token threshold is dated, and the 5.7% to 2.9% figure came from Anthropic's own datasets.
  Changed: added a note that the post predates 1M windows; the figure is later removed (see 2).
- "Gradual decline, not a sudden cliff" was unverified in the fetched page text.
  Not changed: the source's wording is a "performance gradient rather than a hard cliff", which I read in the first fetch.

## 2. lesson-alignment-reviewer
- Retrieval had too many new terms and statistics for Riley's level.
  Changed: removed the failure-rate figures and the contextual-retrieval detail; kept keyword versus meaning search.
- Prompt caching was used before it was defined.
  Changed: defined in the misconception box where it first appears.
- The memory-tool subsection taught implementation (client-side, path validation).
  Changed: cut to "the model asks, your code reads or writes the file".
- "Context engineering" and "context rot" sit close together.
  Not changed: both are short and each is defined once; the context-engineering line is one sub-bullet.
- Optional life-based analogy.
  Not changed: the makerspace setting already matches the mission.

## 3. lesson-pedagogy-reviewer
- Correct options were the longest in three practice questions; some distractors were weak.
  Changed: shortened the correct options and replaced weak distractors in the fifth-call, Sam and BL-212 questions.
- Undefined terms: system prompt, tool definitions, session, system of record, database, latency, knowledge base, embeddings, BM25, sub-agents.
  Changed: defined or reworded each at first use; removed sub-agents.
- Compaction used before its definition.
  Changed: swapped the order of the two bullets.
- Overview and window sections lacked a concrete example.
  Changed: added one makerspace example per overview bullet and one under the window definition.

## 4. lesson-quality-reviewer
- Reading time about 24 minutes (3,600 words), below the 30-minute target.
  Changed: added a worked retrieval trace and a worked "cancelled booking" test of the store table, about 300 words.
- Section labels summed to 38 minutes.
  Changed: relabeled to 2, 2, 4, 5, 5, 4, 6 and 2, a total of 30.
- Short model answers for the open problems.
  Not changed: PREFERENCES.md asks for hints rather than answers unless the learner asks.
