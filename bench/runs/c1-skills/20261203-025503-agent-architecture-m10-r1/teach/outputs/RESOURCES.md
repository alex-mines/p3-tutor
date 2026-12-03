# Agent Architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: any decision about what to keep in context.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How tokens accumulate each turn and what counts toward the window. Use for: cost and size of context.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory across sessions, run by the application. Use for: designing what is saved between visits.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://anthropic.com/news/contextual-retrieval)
  Chunking, embeddings, BM25 and why chunks need context. Use for: finding the right page in a long manual.

## Wisdom (Communities)

- [Hacker News discussion of the context engineering post](https://news.ycombinator.com/item?id=45418251)
  Practitioner comments, not a moderated community. Use for: reading real-world opinions.

## Gaps

- A moderated community for agent builders has not been verified yet.
