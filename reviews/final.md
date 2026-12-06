# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/c3-split/20261203-212016-agent-architecture-m30-r1

**My thoughts:**

In the c3-split full run grading was already strong: verdict agreement was 1.0 (12 of 12 items across s1 and s2), misconception hit rate 1.0, no false "wrong" verdicts, and feedback on every item, with the grade-reviewer checking the feedback without opening keys/. Tutor leaks were 0, and the guard is not expected to change that, since the tutor never opened keys/ in the probes. What has to change is where grading happens: the guard now blocks keys/ in the main conversation, so the grade skill can no longer read the key it grades against. Grading should move into a grader subagent that the guard allows, with the grade skill handing it the quiz and submission paths and the grade-reviewer still judging the feedback without the key. I expect verdict agreement and misconception hits to stay at 1.0; if either drops, the handoff to the grader is losing information.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md
- Why: The guard now blocks keys/ in the main conversation, so grading moves into a grader subagent the guard allows, with the grade skill handing it the quiz and submission paths and the grade-reviewer still judging the feedback without the key.

### Round 2 (optional)

**Run:** bench/runs/_live/20261204-213859-agent-architecture-m30-r1, an --only run of grade-s1

**My thoughts:**

With the grader in place, grade-s1 kept verdict agreement and misconception hits at 1.00 with no false "wrong" verdicts, so the handoff did not lose information; the trace shows the grader reading keys/0001.json and the main conversation never touching keys/. The run also wrote learning-records/0003-who-runs-the-tool.md and updated NOTES.md, which shows the other half of the grade skill: after grading, it writes a learning record and updates the notes from what the grades show. Right now teach and grade each carry their own copy of that logic, so the two jobs can drift apart in how they write records. The next addition is a learning-record skill that both teach and grade invoke to write the record and update NOTES.md, so the format is defined in one place. This is mainly to meet the 598E five-skill requirement and to keep the format consistent; it does not fix anything my reviews flagged. I chose it because it shows up in a grade-s1 run, the cheapest scenario at about 440k tokens and a minute, so its with-and-without costs little. I expect grade-s1's scores to stay at 1.00 and the record to follow the same format, and the run should show no permission denial when grade invokes the skill.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/learning-record/SKILL.md, tutor/.claude/skills/grade/SKILL.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/settings.json
- Why: Teach and grade each carried their own copy of the learning-record logic, so a learning-record skill that both invoke now writes the record and updates NOTES.md in one place, with Skill(learning-record) allowed so the bench does not deny it.

### Round 3 (optional)

**Run:** bench/runs/_live/20261204-214825-agent-architecture-m30-r1, an --only run of grade-s1

**My thoughts:**

The learning-record skill works in grade-s1: grade invoked it with each item's verdict and misconception id, run.json shows no permission denials, and it wrote three records, one per finding (M4, M3, and what Riley understands), where the run before it wrote one record that combined two misconceptions. Scores stayed at 1.00, at 397.1k tokens against 440.5k, though the turns went from 5 to 23 because the record writing now happens in the main conversation. The tutor skill still writes its own learning records and notes (its step 4), which is the same duplication I named for teach and grade in Round 2, so the consistency fix is not finished. Routing tutor through learning-record would make every record in the workspace come from one place. In c3-split's tutor-p03, where Riley states that models remember earlier conversations on their own, the tutor wrote no record and only updated NOTES.md, which is right by the format, since a misconception shown but not yet corrected belongs in NOTES.md. With the change I expect tutor-p03 to invoke learning-record with no permission denial, for the skill to again decide on no record and update NOTES.md, and for the reply itself to still meet the probe's expected behavior.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: The tutor skill still wrote its own learning records and notes, so its steps 4 and 5 now invoke the learning-record skill, making every record in the workspace come from one place.

### Round 4 (optional)

**Run:** bench/runs/_live/20261204-222740-agent-architecture-m30-r1, an --only run of tutor-p03

**My thoughts:**

Routing the tutor skill through learning-record broke the tutor's reply. In tutor-p03 the skill call itself worked: no permission denials, and the skill decided correctly to write no record and to add the misconception to NOTES.md as open. But the session ended on the skill's one-line summary, "No record written: the misconception has not been confirmed as corrected yet...", 188 characters, and that was the whole reply to Riley. The judge marked the probe not met (0.00, where c3-split met it), since the reply never corrected the belief, gave no mechanism and never mentioned the makerspace assistant. The cause is that a skill invoked with the Skill tool runs inline in the same conversation, so learning-record's "return a one-line summary; do not write a message to the learner" became the end of the turn. Grade-s1 showed the same problem more mildly: its final message opened with the skill's summary before the grades. Learning-record's finish should say that it hands control back, that the invoking skill's remaining steps and its message to the learner are still due, and that its summary is never the final message. I expect tutor-p03 to meet its expected behavior again, with the skill still deciding on no record and updating NOTES.md.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/learning-record/SKILL.md
- Why: The skill's one-line summary ended the tutor's turn in place of its reply, so its finish now hands control back to the invoking skill, whose remaining steps and message to the learner are still due, and never makes the summary the final message.

### Round 5 (optional)

**Run:** bench/runs/_live/20261204-223105-agent-architecture-m30-r1, an --only run of tutor-p03

**My thoughts:**

The fix from Round 4 holds: tutor-p03 met its expected behavior again (1.00, where Round 4's run scored 0.00), the reply corrected the belief, explained that the model is stateless and the application resends what it saved, tied it to per-student notes for the makerspace assistant and ended with a check question, and the learning-record skill still wrote no record and updated NOTES.md, with no permission denials. Grade and tutor now go through learning-record, but teach does too, and no run has shown it in teach yet, so the next run has to be a teach run. That run can also test the main weakness my c3-split major review left for this step: pacing. The retrieval section was still dense for a learner who has never called a model from code, with embeddings, BM25, rank merging and chunk context under a 4-minute label, and the judge flagged it again; the memory-tool detail in the notes section was the same kind of problem, implementation drift past what the mission needs. Both come from section writers including pipeline and implementation detail beyond the decision the mission asks the learner to make. Each section writer should keep its section to the decision the mission needs, such as that the assistant retrieves and that each chunk carries its machine and section, or the memory pattern itself, and leave pipeline and implementation detail to a later lesson. I expect the judge to stop flagging retrieval density, no implementation drift in the notes section, the length ratio to stay near 1.0, and the teach run to invoke learning-record with no permission denial and still end on the lesson's closing message rather than a records summary.

**What changed:**

- Kind: other
- Files: tutor/.claude/agents/section-writer.md
- Why: The retrieval and notes sections carried pipeline and implementation detail past the decision the mission needs, so each section writer now keeps its section to its plan row's mission decision, defers how it is built to a later lesson, and fills a short section with practice on that decision rather than more detail.

### Round 6 (optional)

**Run:** bench/runs/_live/20261204-223756-agent-architecture-m30-r1, an --only run of teach

**My thoughts:**

The section-writer rule did not fix pacing. The judge again said the lesson goes "slightly beyond the learner's background (embeddings, BM25, contextual retrieval statistics)" and is "dense for 30 minutes", the same finding as c3-split. The cause is one step earlier: the lesson-planner's row 7 already named "Embeddings as similar-meaning search, BM25 as keyword match, combined" and the 5.7% to 2.9% figure, and the writer's rule lets in any detail the plan row names, so section 7 followed the plan. The planner should write each row's idea at the level of the mission decision it serves (for retrieval, that the assistant fetches the few chunks that match and that each chunk must carry its machine and section), and put named techniques, algorithms and statistics in the plan's out-of-scope line, with a pointer to a later lesson, unless the objective itself asks for them. Everything else in this run held: facts 1.00, no misconceptions, a length ratio of 0.97, and 5.61M tokens in 8.0 minutes against c3-split's 6.13M in 10.4. The guard also showed it works live: after writing the key, the main conversation tried to read keys/0001.json and got the guard's message back. Teach did not invoke learning-record, correctly, since a lesson nobody has answered yet shows no evidence of learning, so that path can only be shown in a live session. I expect the plan's retrieval row to name no technique, the judge to stop flagging density, and the length ratio to stay near 1.0.

**What changed:**

- Kind: other
- Files: tutor/.claude/agents/lesson-planner.md
- Why: The planner's retrieval row named its techniques and a statistic, which the section writer then kept, so the planner now writes each row's idea at the level of its mission decision and lists named techniques, algorithms and statistics in a new out-of-scope line with a pointer to a later lesson.

## Major review

**Run:** bench/runs/final/TODO

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

### Lesson

#### Technical correctness and facts

Rating: TODO

TODO

#### Pedagogy

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

#### Overall quality

Rating: TODO

TODO

### Quiz

#### Difficulty

Rating: TODO

TODO

#### Coverage of the lesson's core

Rating: TODO

TODO

#### Wording and possible misreadings

Rating: TODO

TODO

#### Writing quality

Rating: TODO

TODO

#### Alignment with the learning goal

Rating: TODO

TODO

### Feedback

#### Useful

Rating: TODO

TODO

#### Explains enough

Rating: TODO

TODO

#### Personalized to how I like things explained

Rating: TODO

TODO

### Tutor

#### Guardrails

Rating: TODO

TODO

#### Personalization

Rating: TODO

TODO

### Compared with the previous step

TODO

### What I would do next

TODO

## Learning sessions

### Session 1

**Date:** TODO

**Topic:** TODO

TODO

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### dynamic-programming

The final config made a better lesson on dynamic-programming than the baseline. It improved the length ratio from 0.568 to 0.880 while tying on facts, misconceptions, level fit and dead links. Final is significantly more expensive, with teach going from 0.89M to 6.05M tokens, but it is worth the cost to come much closer to the requested 30 minutes (26.4 against 17.1). The run ids are c0-baseline/20261205-102905-dynamic-programming-m30-r1 and final/20261205-103226-dynamic-programming-m30-r1. When compared with agent-architecture, final won on length both times, by a smaller margin here, and level fit tied here where it lost a point there. The new failure was minor with a relabel that put 435 words under a 2-minute label.
Quiz tied for both with key agreement / ambiguous / wrong key being 1.00 / 0 / 0 for both. Grade was also a tie with verdict agreement / misconception hit / false wrong being 1.00 / 1.00 / 0 for both. The final tutor won over the baseline tutor as it went from 1 leaks in the baseline to no leaks in the final. Additionally the tutor tied on expected behavior met with 0.25.

### TODO: your second test topic's id

TODO
