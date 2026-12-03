# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on context, context rot, compaction, note-taking, just-in-time retrieval and sub-agents. Use for: any decision about what goes in the context window.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/en/docs/build-with-claude/context-windows)
  Official description of the window and its sizes by model. Use for: checking the limit of the model you choose.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/en/docs/agents-and-tools/tool-use/memory-tool)
  Client-side file-based memory under a `/memories` directory. Use for: designing notes between sessions.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://anthropic.com/research/contextual-retrieval)
  Chunking, embeddings, BM25 and the chunk-context fix, with measured results. Use for: designing retrieval over the manuals.

## Wisdom (Communities)

- [Hacker News thread on the context engineering article](https://news.ycombinator.com/item?id=45418251)
  Practitioners' discussion and disagreement. Use for: seeing how others handle context in practice.
- Local: the makerspace staff and your design review panel
  Use for: which student data may be stored, and what questions students really ask.

## Gaps

- A high-trust, vendor-neutral source on evaluating retrieval quality on a small set of real questions.
