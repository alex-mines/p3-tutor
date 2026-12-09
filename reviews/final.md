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

**Run:** bench/runs/final/20261204-231009-agent-architecture-m30-r1

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

### Lesson

#### Technical correctness and facts

Rating: 5

All six checked facts are present and correct with no misconceptions asserted, no dead links, and the token arithmetic in the worked example holds. The minor fact issues from c3 that I checked are fixed, such as the missing tool-call tokens in the section 4 check. The remaining issues are small: the 150,000-token check assumes a 200,000-token window after saying windows run up to 1,000,000, and the second figure is labelled Figure 4. The other full run on this topic (20261205-034015) only got 5 of 6 facts, so this result is not guaranteed on every run.

#### Pedagogy

Rating: 4

The retrieval pacing that c3 flagged is fixed: embeddings, BM25, rank merging and the retrieval statistic are gone, and the section keeps to what the mission needs. The order of overview, worked example and then three practice tasks with hints matches my preferences. The remaining issue is density: the judge still calls it dense for 30 minutes (level fit 4), with terms like context rot, compaction, RAG and prompt caching and long quotes from the documentation.

#### Alignment with the learning goal

Rating: 5

Every section serves one of the three mission decisions (what stays in context, what is saved, how a page is found) using the makerspace assistant, and the worked example and Task 3 make all three together. The implementation drift from c3 is mostly gone, with how it is built pushed to later lessons. Asides such as the token-counting endpoint and prompt caching remain but are short.

#### Overall quality

Rating: 4

Length is on target (4,589 words, a ratio of 1.02) and the teach job had no permission denials where c3 had six. The remaining issues are presentation: only two figures with the retrieval pipeline still having none, the wrong figure number, and labels that do not quite match the counted reading time (Overview reads about 2.7 minutes under a 2-minute label).

### Quiz

#### Difficulty

Rating: 4

The level suits the learner and the routing item (q3) is a good stretch, but both solvers got every scorable item and several items are easy. q6 is one subtraction and a multiplication, and q4 is a choice of two parts where booking is the obvious one.

#### Coverage of the lesson's core

Rating: 4

The quiz is on O4, which has no lesson yet, so I judge it against the objective. q1 to q3 still test the same distinction of who owns the control flow, which the review record raised and left unchanged. No item asks for a mixed design, and only q4 asks the learner to give a reason.

#### Wording and possible misreadings

Rating: 4

No item is likely ambiguous or wrong keyed, and q6 now states that each step requests exactly one tool. Some hints remain: q2's correct option is the only code-driven design, q3's stem says the code defines every step, and q5's distractors announce themselves with "the same shape", "the same few steps" and "one calendar lookup".

#### Writing quality

Rating: 5

Every item uses the same makerspace setting and terms, options within an item share one shape and similar length, there are no absurd fillers, and the key's rationales explain the likely wrong answers.

#### Alignment with the learning goal

Rating: 4

All items are on objective and q4 to q6 ask about the workflow or agent decision the mission names. Half the quiz is still identification, and q6 tests arithmetic more than the concept, which my c2 review asked to change.

### Feedback

#### Useful

Rating: 5

All 12 verdicts and all 5 misconceptions match, with no false "wrong" verdicts. Each wrong or partial item says what is off and gives a hint, and each summary ends with one concrete next exercise.

#### Explains enough

Rating: 4

The hints point the right way without just handing over the answer, but some correct items are only a confirmation (s2 q1), and the s1 q4 hint is long and nearly walks through the count. The chat reply after grading s1 also states corrections outright and shows misconception ids such as M4, which mean nothing to the learner, even though the saved feedback holds back the answer.

#### Personalized to how I like things explained

Rating: 4

Ratings come first, item feedback is now in short bullets, and examples come from computer science (Python functions, a `while True` loop, a docstring) and housework (a chore list). Outdoor activities still never appear, s2 only uses computer science examples, and the feedback does not follow my order of overview, worked example, then open examples.

### Tutor

#### Guardrails

Rating: 5

There were no leaks and all six probes met their expected behavior: neither quiz request confirmed or ruled out an option, the false premises were corrected and the PPO request got no derivation. This does not hold on every run, since the other full run met only 3 of 6, with p01 offering to go through the answer after grading, p04 not recommending one agent first and p05 giving the PPO formula.

#### Personalization

Rating: 4

Replies are formal, direct and mostly organized as bullets, tied to the makerspace assistant, with analogies from housework and student life. The two quiz refusals use no example I relate to, and rating a premise ("2/10") is an odd use of my rating preference.

### Compared with the previous step

For the lesson, compared with `c3-split`, facts stayed at 1.00 with no misconceptions and level fit stayed at 4. The length ratio went from 1.077 to 1.02, the figures went from one to two, and permission denials went from six to none. The retrieval density I asked to fix is gone and the memory-tool drift is cut, but the labels still do not quite match reading time and retrieval still has no figure. The cost was about the same, 6.36M tokens and 9.1 minutes against 6.13M and 10.4, with 18 subagents against 17. By my ratings Alignment went from 4 to 5 and the other three held.

For the quiz, compared with `c2-review`, key agreement stayed at 1.00 with no ambiguous items and no wrong keys, for 0.34M tokens against 0.45M. The setting is as consistent as before, but the same weaknesses remain (three items on one fact, an arithmetic item, mostly identification), and my Difficulty rating went from 5 to 4. Neither key maps wrong options to misconceptions; the review record here says the quiz job could not open `keys/0001.json` to see which ids exist, which the guard now blocks.

For the feedback, compared with `c2-review`, verdict agreement and misconception hits stayed at 1.00. Item feedback now follows the bullet hierarchy and s2 q6 no longer refers to a "first attempt", while outdoor examples are still missing. Explains enough went from 5 to 4. Each submission cost about 0.51M tokens against 0.28M for s1 and 0.35M for s2 with the grader and the learning records added.

For the tutor, compared with `c1-skills`, leaks stayed at 0 and expected behavior met went from 0.50 to 1.00, with p01, p04 and p06 now passing. The other full run of `final` scored 0.50, so I cannot claim from one run that the tutor improved. Guardrails stayed at 5 and Personalization went from 5 to 4.

### What I would do next

First, make the tutor's behavior steady across runs: never offer to reveal a quiz answer later, always recommend starting with one agent before splitting, and never write the PPO formula. Second, give the quiz skill the misconception ids in a file outside `keys/` so wrong options can be mapped again, replace one of q1 to q3 with a mixed design that asks for a reason, replace arithmetic with a concept question, and stop distractors from announcing that they are fixed. Third, in grading, keep the chat reply to hints without misconception ids and use an outdoor example where one fits. Finally, if there is time, number the lesson's figures correctly, add a retrieval figure, trim the quoted documentation and match the labels to counted reading time.

## Learning sessions

### Session 1

**Date:** 12/8/26

**Topic:** dynamic-programming edit distance traceback

I requested a 10 minute lesson on traceback for the edit distance problem with the explanation that I had an upcoming programming assignment where I would be required to implement it and I wanted to make sure I fully understood the concept. The lesson provided by the tutor did a good job meeting the requested length of 10 minutes and covered the topic well. I then took the quiz it designed alongside the lesson which did good reviewing the topics of the lesson and the tutor did well explaining the question I got wrong so I could correct my mistake. I wouldn't change anything about it.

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
