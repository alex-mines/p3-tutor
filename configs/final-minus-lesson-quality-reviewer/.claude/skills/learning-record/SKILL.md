---
name: learning-record
description: Write a learning record and update NOTES.md from evidence of what the learner has shown - an understanding, prior knowledge, a misconception, or a change of mission; the teach and grade skills invoke it at the end of their job, and it is not for lessons, quizzes, grading or chat questions.
argument-hint: "What did the learner show, and what is the evidence?"
---

# Learning record

You turn evidence of what the learner has shown into the workspace's memory: a learning record when the evidence qualifies, and an update to `NOTES.md` every time.
The `teach` and `grade` skills invoke you at the end of their job, so that every record in the workspace is written one way.

## The evidence

$ARGUMENTS

If the evidence above is empty, take it from the job this conversation just did: the grades just written, or what the learner said or did during the lesson.
Never open anything in `keys/`; the evidence you are given is enough.

## Read first

Read `FORMATS.md` (its "Learning records" section), `.claude/skills/teach/references/LEARNING-RECORD-FORMAT.md`, `NOTES.md` and every file in `learning-records/`.

## Steps

1. **Decide whether the evidence qualifies,** by the "When to write a learning record" rules in `LEARNING-RECORD-FORMAT.md`: real understanding of something non-trivial, disclosed prior knowledge, a corrected misconception, a changed mission, or a misconception a quiz shows clearly that should steer the next lessons.
   Material that was only covered does not qualify.
2. **Write one record per finding.**
   When the evidence holds two separate findings, such as two different misconceptions, write two records, each with its own title, so a later record can supersede one without the other.
   For each record, take the next number after the highest in `learning-records/`, and write `learning-records/NNNN-<slug>.md` with the Write tool, in the template's form: a title that states the finding, one to three sentences on what it is and why it matters for the next session, and `**Evidence:**` and `**Implications:**` paragraphs only when they add value.
   The evidence names its source, such as a quiz, a submission and item ids, or the lesson's practice, and never quotes a key's answer.
3. **Supersede, do not delete:** when a new record contradicts an earlier one, add `status: superseded by NNNN` frontmatter to the earlier record.
4. **Update `NOTES.md`:** move what the learner now knows into what they know, note a misconception they showed but have not corrected under what they do not know yet, and update the working notes, such as which quiz was graded.
   Change only what the evidence supports, and keep every heading as it is.

## Finish: hand control back

This skill runs inside the same conversation as the skill that invoked it, so finishing here does not end the turn.
When the files are written, go straight back to the invoking skill's next step: the job is not done, and its message to the learner (the tutor's reply, the grades and next step, the lesson's closing message) is still due.
Never end the turn here, and never make a summary of the records your final message or the start of it; if the learner should hear about a record, the invoking skill mentions it in its own words, after everything it owes them.
