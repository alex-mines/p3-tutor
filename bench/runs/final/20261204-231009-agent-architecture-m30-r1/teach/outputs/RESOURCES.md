# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, structured note-taking, sub-agents. Use for: what to keep in context, what to save outside it.
- [Docs: Context windows (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how history accumulates each turn, context rot, compaction and tool result clearing. Use for: how the window fills and what it costs.
- [Article: "Introducing Contextual Retrieval" (Anthropic Engineering)](https://www.anthropic.com/engineering/contextual-retrieval)
  Basic RAG (chunk, embed, search), BM25 versus embeddings, retrieval failure rates, and the "under 200,000 tokens, just put it in the prompt" note. Use for: how the assistant finds the right page in a long manual.
- [Docs: Token counting (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/token-counting)
  Count tokens before sending a request. Use for: estimating cost per request.

## Wisdom (Communities)

- None added yet; the learner has not been asked about communities. Candidate to ask about: the university's own makerspace staff and the team's course instructors, as the real users and reviewers of the assistant.

## Gaps

- A high-trust, beginner-level source on designing per-user memory (what to store about a student between visits) has not been found.
