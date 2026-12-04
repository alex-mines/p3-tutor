# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context window limits, context rot, just-in-time retrieval, compaction, structured note-taking, sub-agents. Use for: what to keep in context, and how to keep an agent within a window on long tasks.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How a file-based, client-side memory persists between sessions. Use for: designing what an assistant saves between visits.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunks, embeddings, BM25, and when retrieval is needed at all (knowledge bases under 200,000 tokens fit in the prompt). Use for: finding the right page in a long manual.
- [Article: "Building effective agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/building-effective-agents)
  Names retrieval, tools and memory as augmentations of the model; workflows versus agents. Use for: later lessons on architecture choices.

- [Docs: Prompt caching (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  How a repeated prefix is discounted on later calls. Use for: cost per request when the system prompt and tool definitions repeat.

## Wisdom (Communities)

## Gaps

- No community chosen yet for testing agent designs; the learner has not opted out of communities. Find one in a later lesson.
