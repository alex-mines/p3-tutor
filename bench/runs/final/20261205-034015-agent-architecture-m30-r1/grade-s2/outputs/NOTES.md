# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

- The model outputs a tool request (name plus arguments) and the program runs it and returns the result as the next input, when asked directly (learning record 0003).

## What Riley does not know yet
- Misconception M4 resurfaced in reasoning: wrote that the model runs the tools itself (learning record 0003).
- Open misconception M6: expects a stalled agent to eventually succeed, and does not yet see the need for a step limit (learning record 0004).
- Believes the model picks a tool by its name alone; does not yet see that the tool's description and parameters guide the choice.
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s2` is graded (7/10); `s1` has not been graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
