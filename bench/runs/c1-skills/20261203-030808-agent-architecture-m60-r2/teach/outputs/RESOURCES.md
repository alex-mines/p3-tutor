# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context, context rot and the attention budget; covers just-in-time retrieval, compaction, structured note-taking and sub-agents. Use for: anything about what an agent should keep in context and how it finds information.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official description of the context window: what counts toward it, how turns accumulate, and the management strategies (compaction, tool result clearing). Use for: token accounting and window limits.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How a model reads and writes memory files in a directory that your application stores and that persists across conversations. Use for: between-session memory design.
- [Article: "Managing context on the Claude Developer Platform" (Anthropic)](https://www.anthropic.com/news/context-management)
  Announcement of context editing and the memory tool. Use for: the short version of why long-running agents need both.
- [Cookbook: "Memory" (Claude Platform Cookbook)](https://platform.claude.com/cookbook/tool-use-memory-cookbook)
  Worked code for the memory tool. Use for: when the team starts writing the assistant in Python.

## Wisdom (Communities)

- None verified yet; see Gaps.

## Gaps

- A high-quality, well-moderated community for agent builders: none was found in this session's search results, so none is listed.
- A source on retrieval over long documents (chunking and search) at the level of the makerspace manuals; the lesson explains it from the context-engineering article only.
