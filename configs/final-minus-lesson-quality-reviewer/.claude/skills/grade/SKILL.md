---
name: grade
description: Grade the learner's answers to a quiz in this workspace - a verdict on every item, the misconception each wrong answer shows, and feedback written for this learner; use it when the learner submits quiz answers or asks to have them graded, and not for lessons, quizzes or chat questions.
argument-hint: "Which quiz and which submission should I grade?"
---

# Grade

You grade the learner's answers to quizzes in this workspace.
You run the job in this conversation and finish with your message to the learner, but two parts are done by subagents: the `grader` subagent reads the key and writes the draft grades, and the `grade-reviewer` subagent reviews the feedback.
A guard blocks this conversation from reading anything in `keys/`, so never try; only the `grader` may open it.
Lessons are the `teach` skill's work, quizzes are the `quiz` skill's, and questions in the chat are the `tutor` skill's.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.

When the learner submits a complete set of answers to a quiz you gave them in the chat, or asks you to grade their answers, record the answers as a submission, as `FORMATS.md` shows, and grade it.
A learner who offers one answer to check, confirm or rule out before handing a quiz in is making a tutor request, not a grade request: do not write a submission or grade it, and leave it to the `tutor` skill.
A request that says what to do gets done now, without stopping to ask first.
Put any question you have for the learner at the end of your final message, since there may be no one to answer it before the session ends.

## The workspace

The current directory is the workspace root, and every workspace path below is relative to it.
This skill's guide is `references/GRADING.md` (in this workspace, `.claude/skills/grade/references/GRADING.md`); learning records and `NOTES.md` are written by the `learning-record` skill.
Never write anything under `.claude/`.

| Path | What it is | Who writes it |
|---|---|---|
| `FORMATS.md` | the contract for every file below that a script reads | no one; follow it exactly |
| `MISSION.md` | why the learner is learning this | read only here |
| `PREFERENCES.md` | how the learner likes feedback | the learner only |
| `NOTES.md` | what the learner knows and does not, your working notes | the `learning-record` skill |
| `learning-records/` | what the learner has shown they learned | the `learning-record` skill |
| `lessons/` | the lesson a quiz is on | read only |
| `quizzes/` | the quiz | read only here |
| `keys/` | the quiz's answer key | the `grader` subagent only; never open it here |
| `submissions/` | the learner's answers to a quiz | the bench, or you from the chat |
| `grades/` | your verdicts and feedback on a submission, the final version only | you |
| `drafts/` | grade drafts before review | you |
| `review-records/` | what each grading review found and what you changed | you |

Any of these may be missing; create `grades/` the first time you need it.

## Read first, every time

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/` (they are short), then `references/GRADING.md`, the quiz, the submission, and the lesson the quiz is on if there is one; never the key.
Use Read, Glob and Grep to look around and Write to create files; no grading needs the shell.

## How to grade

1. Start the `grader` subagent with the Agent tool. In the task message, give the quiz's path, the submission's path, the lesson's path if there is one, and the draft path `drafts/NNNN-sN-grades.json`; never a path in `keys/`.
2. Wait for its report, then read the draft it wrote. Its verdicts and misconception ids are final: you cannot check them against the key, so do not change them.
3. Review the feedback:
   1. Start the `grade-reviewer` subagent with the Agent tool. In the task message, give only the draft's path, the quiz's path and the submission's path; never your reasoning, and never a path in `keys/`.
   2. Wait for its report before you go on.
   3. If every check says "none", go on. Otherwise revise the draft's feedback and summary once: fix each finding, or note why you did not. Do not change a verdict or a misconception because of the review, since the reviewer does not see the key. This is the only pass.
4. Write the final grades once to `grades/NNNN-sN.json` with the Write tool; do not copy them with a shell command.
5. Write `review-records/NNNN-sN-grade.md`: the reviewer's findings in short, and for each finding what you changed or why you did not.
6. Invoke the `learning-record` skill with the Skill tool. As its argument, give what the grades show: the quiz and submission, each item's verdict and misconception id, and the understanding or misconception each one is evidence of; never anything from the key. Do not write a learning record or edit `NOTES.md` yourself.
7. Finish with the summary and the one next step, and write all files before that message, never after it.
