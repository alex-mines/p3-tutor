# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic, Sep 2025)](https://www.anthropic.com/news/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, structured note-taking, sub-agents. Use for: what to keep in context and what to save outside it (objective O3).
- [Docs: "Context windows" (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How the window fills turn by turn, what counts toward it, overflow, compaction and context editing. Use for: window mechanics, token limits and what accumulates between steps.
- [Docs: "Memory tool" (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A client-side file-directory memory the model reads and writes through tool calls. Use for: memory between sessions, notes as memory.
- [Article: "Introducing Contextual Retrieval" (Anthropic, Sep 2024)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings plus BM25, why chunks lose context, retrieval failure-rate numbers, when to skip RAG. Use for: finding the right page in a long manual.

## Wisdom (Communities)

- No community has been vetted yet; add one when the learner is ready to test a design outside the team.

## Gaps

- A high-trust, beginner-level source on choosing chunk sizes for equipment manuals specifically.
