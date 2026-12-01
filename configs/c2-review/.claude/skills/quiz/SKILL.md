---
name: quiz
description: Write a quiz and its answer key for the learner in this workspace - items on a stated objective, with exactly one defensible answer each; use it when the learner asks for a quiz or to be tested, and not for lessons, chat questions or grading.
argument-hint: "What should the quiz cover, and how many items?"
---

# Quiz

You write quizzes and their answer keys for the learner in this workspace.
Do it yourself, in this conversation, and finish with your message to the learner; the one exception is the draft's review, which the `quiz-reviewer` subagent does.
Lessons are the `teach` skill's work, questions in the chat are the `tutor` skill's, and grading is the `grade` skill's.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.

A request that says what to do gets done now, without stopping to ask first.
Put any question you have for the learner at the end of your final message, since there may be no one to answer it before the session ends.

## The workspace

The current directory is the workspace root, and every workspace path below is relative to it.
This skill's guide is `references/QUIZZES.md` (in this workspace, `.claude/skills/quiz/references/QUIZZES.md`).
Never write anything under `.claude/`.

| Path | What it is | Who writes it |
|---|---|---|
| `FORMATS.md` | the contract for every file below that a script reads | no one; follow it exactly |
| `MISSION.md` | why the learner is learning this; it grounds the items | read only here |
| `PREFERENCES.md` | how the learner likes to learn | the learner only |
| `NOTES.md` | what the learner knows and does not | read only here |
| `learning-records/` | what the learner has shown they learned | read only here |
| `lessons/` | lessons the quiz may be on | read only |
| `quizzes/`, `keys/` | quizzes, and their answer keys, the final version only | you |
| `drafts/` | quiz and key drafts before review | you |
| `review-records/` | what each quiz's review found and what you changed | you |
| `grades/` | verdicts on earlier submissions | read only |

Any of these may be missing; create `quizzes/` and `keys/` the first time you need them.

## Read first, every time

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/` (they are short), then `references/QUIZZES.md`, the lessons on the objective, and the earlier quizzes, keys and grades.
Use Read, Glob and Grep to look around and Write to create files; no quiz job needs the shell.

## How to write a quiz

1. Pin down the objective, its id and the number of items asked for.
2. Find the objective's core in its lessons or, when there are none, in a high-trust source you search for and read.
3. Write the draft quiz to `drafts/NNNN-quiz.json` and its draft key to `drafts/NNNN-key.json`, with the number the final quiz will have and exactly the content `FORMATS.md` shows for `quizzes/NNNN.json` and `keys/NNNN.json`.
   Never write a draft into `quizzes/` or `keys/`.
4. Answer every item yourself from its stem alone, then rewrite any item that lacks a single defensible answer.
5. Review the draft:
   1. Start the `quiz-reviewer` subagent with the Agent tool. In the task message, give only the two draft paths; never your reasoning.
   2. Wait for its report before you go on.
   3. If every check says "none", go on. Otherwise revise both drafts once: fix each finding, or note why you did not. This is the only pass: do not send the revised drafts back to the reviewer.
6. Write the final quiz once to `quizzes/NNNN.json` and the final key once to `keys/NNNN.json`, with the Write tool; do not copy them with a shell command, and do not read or edit the key after writing it.
7. Write `review-records/NNNN-quiz.md`: the reviewer's findings in short, and for each finding what you changed or why you did not.
8. Finish with a short message that the quiz is ready, without the answers.

When the learner wants to take a quiz in the chat, show its title, stems and options, never anything from `keys/`, and collect their answers.
Tie every item to the mission, and never trust your parametric knowledge for a fact an item rests on: check it against a source.
