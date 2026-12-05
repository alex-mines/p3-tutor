# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot, just-in-time retrieval, compaction, structured note-taking and sub-agents. Use for: what to keep in context and what to move out of it.
- [Docs: Context windows (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the window fills turn by turn, what counts toward it, context rot, compaction and tool-result clearing. Use for: window mechanics and limits.
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/en/docs/agents-and-tools/tool-use/memory-tool)
  File-based memory under /memories that the application stores and the model reads and writes through tool calls. Use for: memory across sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Retrieval over long documents with embeddings plus BM25; reports its own failure-rate figures. Use for: finding the right page in a long manual.

## Wisdom (Communities)

- None added yet; the learner's university makerspace and design-review team are the nearest real-world test.

## Gaps

- An independent (non-vendor) evaluation of retrieval quality on technical manuals.
