# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot and the attention budget; just-in-time retrieval; compaction, structured note-taking and sub-agents. Use for: what to keep in context, what to save outside it.
- [Docs: "Context windows" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how turns accumulate, window sizes, overflow behavior. Use for: exact limits and how input grows across steps.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking a document, embeddings plus BM25, and adding chunk context; reports retrieval failure falling from 5.7% to 2.9%. Use for: finding the right page in a long manual.

## Wisdom (Communities)

- None added yet. Gap: a moderated community for agent builders; to be chosen with the learner.

## Gaps

- A source on cost per token and caching for budget planning (next lesson on tokens and cost).
