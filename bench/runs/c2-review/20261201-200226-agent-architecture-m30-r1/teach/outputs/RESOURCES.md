# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, just-in-time retrieval, compaction, structured note-taking and sub-agents. Use for: what to keep in the context window and how to keep long tasks coherent.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how turns accumulate, compaction and context editing. Use for: window sizes, limits and what a request really sends.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based, client-side memory that persists across sessions, with its commands and security notes. Use for: designing what the assistant saves between visits.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  RAG, chunking, embeddings versus BM25, failure-rate figures and the skip-RAG note for knowledge bases under about 200,000 tokens. Use for: how to find the right page in a long manual.

## Wisdom (Communities)

- Local: the design review team and the makerspace staff
  Use for: deciding which facts the assistant must never get wrong.

## Gaps

- A high-moderation community for agent builders has not been vetted yet.
- A source on pricing and cost per request is still needed for the budget part of the mission.
