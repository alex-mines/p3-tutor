# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: what to keep in context, and how agents remember across long tasks.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history accumulates each turn, overflow behaviour, compaction. Use for: the mechanics and limits of the window.
- [Docs: Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A client-side file store (`/memories`) the application runs and the model reads and writes through tool calls. Use for: memory across sessions, and its security duties.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  RAG, chunking, embeddings, BM25, the 200,000-token "just use a longer prompt" rule, and the top-20-chunk results. Use for: finding the right page in a long manual.
- [Docs: Glossary (Claude Platform Docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token and context window, with the rough characters-per-token figure. Use for: what a token is and how to estimate size.

## Wisdom (Communities)

- Local: the makerspace's own staff and the senior design team's faculty advisor
  Use for: testing the assistant against real student questions and the real manuals.

## Gaps

- No source found yet on budgeting cost per request for a small project; a later lesson on cost should look for one.
