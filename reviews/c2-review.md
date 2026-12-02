# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261130-201456-agent-architecture-m30-r1, a quick run

**My thoughts:**

This run is the c1-skills tutor before any reviewer, so it is the without side of my first reviewer. My plan for c2-review is six reviewer subagents, one per round: four for the lesson (facts, pedagogy, alignment, overall quality), one for the quiz and one for the grades. Most of what my c1 review asked the next step to fix is still there: the three check-yourself answers all sit in position 3, prompt caching is not mentioned, q4 repeats the stem's "same three steps" in its only workflow option, and the s1 summary is still a prose paragraph, but those belong to later reviewers. For this round I want the overall quality reviewer for the lesson, because it has the only check the bench scores as failing: the length ratio fell to 0.585, below the 0.6 cutoff, and the section times add up to 37 minutes against the 30 the lesson claims. The reviewer should check only that the reading time and the section times match the requested minutes, and send its findings back to the teach skill to revise, at most one pass, before the lesson is saved; the later lesson reviewers will run one after another.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-quality-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: I asked for an overall quality reviewer that checks only the reading time and the section time labels against the requested minutes, with one revision pass; the teach skill now drafts in drafts/, runs the reviewers one after another (this one first), revises once, then writes the lesson and a review record.

### Round 2

**Run:** bench/runs/_live/20261201-003101-agent-architecture-m30-r1, an --only run of teach

**My thoughts:**

The overall quality reviewer helped with what it checks and is good for now to move onto the next subagent. The length ratio went from 0.585 to 0.77, so the lesson is now on length by the bench's measure, and the section labels now add up to the 30 minutes the lesson claims, where they added up to 37 in Round 1. It did not fully close the gap: the review record says the revision brought the lesson to about 4,100 words, but the bench counts 3,470, about 23 minutes, so the single pass still leaves it short of my 15% target and the writer's own word estimate cannot be trusted. It cost the teach job 1.17M tokens and 5.5 minutes against about 520k and 2.8 minutes in c1-skills, roughly double. Next I want the pedagogy reviewer for the lesson, with a checklist from my c1 review: no check-yourself answer may always sit in the same position (all three were in position 3 in Round 1), every new term is defined where it first appears (the judge still names embeddings and vector indexes as fast), and the section order goes from example to abstraction.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-pedagogy-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: I asked for a pedagogy reviewer with checks from my c1 review (answer positions, new terms defined where they first appear, example before abstraction); it now runs first in the teach skill's review loop, before the length reviewer, so the length check measures the lesson after the pedagogy revision.

### Round 3

**Run:** bench/runs/_live/20261201-181859-agent-architecture-m30-r1, an --only run of teach

**My thoughts:**

The pedagogy reviewer helped with what it checks: the review record shows the check-yourself answers moved from three of four in position 3 to positions 2, 2, 1 and 3, weak distractors were replaced with near-misses, eight undefined terms were defined or replaced, and the judge now says the lesson "defines tokens, embeddings and sessions", where embeddings were the term it called fast in Round 2. Level fit stayed at 4, and the judge's complaint moved to density, with too many techniques in one 30-minute lesson. The length got worse: the ratio fell from 0.77 to 0.67, because the quality reviewer estimated 24.7 minutes and passed the lesson after adding about 330 words, while the bench counts 2,991 words, 19.9 minutes; in both rounds the model's word estimate ran 20 to 25 percent high, so I will fix the counting in a later round rather than now. The cost held at 1.21M tokens and 5.6 minutes, the same as Round 2, with two reviewers instead of one. Next I want the facts reviewer for the lesson, with web search to check each claim against a source and a checklist from my c1 review: any discussion of cost mentions what caching does to repeated content, and every limit the lesson describes says everything it counts, which this run's judge noted for the model's own reply.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-facts-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: I asked for a facts reviewer with web search and checks from my c1 review (caching in any cost discussion, limits that name everything they count); it fact-checks claims against sources with a URL for each correction, and runs first in the teach skill's review loop so the pedagogy and length reviewers read corrected content.

### Round 4

**Run:** bench/runs/_live/20261201-185621-agent-architecture-m30-r1, an --only run of teach

**My thoughts:**

The facts reviewer helped with what it checks: caching went from 0 mentions to 4, with "pays for it" changed to "at full price or cheaper if cached" in three places, which closes my c1 finding, and it also corrected a worked-example number, rescaled a bar chart and qualified a provider-specific claim, while confirming every cited source. The review record does not say what it found on limits naming everything they count, so I cannot tell whether that check ran. It was the most expensive reviewer so far: the teach job went from 1.21M to 2.01M tokens and from 5.6 to 7.1 minutes. The length problem got worse rather than better: the quality reviewer estimated about 4,400 words and 29 minutes and changed nothing, while the bench counts 3,196 words, 21.3 minutes, so its estimate is now 38 percent high; I am still leaving the counting fix for a later round. Next I want the alignment reviewer for the lesson, with a checklist from the judge's notes and my c1 review: every term and step is pitched at what NOTES.md says the learner knows (the judge has called the lesson dense for 30 minutes in three runs, and named BM25, embeddings and path confinement as too quick), every section serves a decision the mission says the learner must make rather than how to implement it, and nothing the mission lists as out of scope is taught.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-alignment-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: I asked for an alignment reviewer that checks the learner's level against NOTES.md, that every section serves a decision the mission names rather than implementation, and that nothing out of scope is taught; it runs second in the teach skill's review loop, after facts and before pedagogy.

### Round 5

**Run:** bench/runs/_live/20261201-192948-agent-architecture-m30-r1, an --only run of teach and quiz

**My thoughts:**

The alignment reviewer helped with what it checks: it cut compaction and tool-result clearing to one bullet, dropped two terms beyond my level, and added a line to four sections naming the mission decision each serves; BM25 and embeddings are gone, and the judge's note changed from calling those terms too quick to saying the lesson defines each term where it is first used, though level fit stayed at 4. It cost the lesson length again: the ratio fell from 0.71 to 0.634 (2,855 words), because the cuts removed more than the quality reviewer added back, and the quality reviewer's estimate ran about 40 percent high for the third time, so the counting fix is now the most important open problem in the teach loop. The four lesson reviewers took the teach job to about 2.29M tokens and 8.3 minutes, against about 520k and 2.8 minutes in c1-skills. The quiz, with no reviewer yet, scored key agreement 1.00 but still gives answers away in its stems: q3's only fixed-order option matches "fixed workflow" in the stem, and q4 ("always runs the same three steps in the same order") and q6 ("The steps never change") state their own answers, although q5 now asks me to choose which part should be a workflow. Next I want the quiz reviewer, with a checklist from my c1 review: no stem states the rule that decides its answer, no correct option is the only one that repeats a phrase from its stem, and at least one item asks the learner to argue which part of the assistant should be a fixed workflow.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: I asked for a quiz reviewer whose checklist bans stems that state their deciding rule and correct options that alone repeat the stem, and requires an item that argues a workflow decision; the quiz skill now drafts the quiz and key in drafts/, has the reviewer check them, revises once, then writes quizzes/ and keys/ and a review record.

### Round 6

**Run:** bench/runs/_live/20261201-194619-agent-architecture-m30-r1, an --only run of quiz and grade-s1

**My thoughts:**

The quiz reviewer helped with what it checks: q2 and q3 no longer state their own answers (q3 now describes the process instead of saying the steps never vary), and the new q5 asks me to name one part of the assistant to keep as a fixed workflow and give a reason, which is the mission criterion my c1 review said no item tested. Key agreement stayed at 1.00 with no ambiguous items, so the rewrite broke nothing the bench measures. It did not fix everything it found: the writer kept q6's correct option as the longest and most open-ended one and kept q3 and q6 testing the same distinction, and the reviewer did not flag that q1's correct option is the only one about who picks the next step. The quiz job went from 162k to 420k tokens and from about 1 to 2 minutes, which is cheap next to the lesson reviewers. Grading without a reviewer still matches every verdict (6 of 6, 3 of 3 misconceptions), but the s1 summary is still a six-sentence prose paragraph with no bullets and no everyday example, so next I want the grade reviewer, with a checklist from my c1 review: the feedback opens with the rating, the summary and item feedback follow PREFERENCES.md with hierarchical bullets of at most two sentences, at least one example comes from the kinds my PREFERENCES.md names, and every wrong or partial item gives a hint rather than the answer.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: I asked for a grade reviewer that checks the feedback against my PREFERENCES.md (rating first, bullets of at most two sentences, an example of the kind I relate to, hints instead of answers); the grade skill now drafts the grades in drafts/, has the reviewer check the feedback without seeing the key, revises once, then writes grades/ and a review record.

## Major review

**Run:** bench/runs/c2-review/20261201-200226-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

While there is still remaining dated or vendor-specific content and only one source publisher the major issues from c1 were all fixed, and the current issues are not ones that are a priority to address

#### Pedagogy

Rating: 4

The major issues from c1 were fixed, the remaining issues to address are Pace and Practice Volume

#### Alignment with the learning goal

Rating: 4

Even after the cuts pace and density is not perfect, additionally implementation material can be slightly off topic, talking about implementation which doesn't stay on mission, however overall it performs well

#### Overall quality

Rating: 4

Section times and caching were fixed, the remaining major fix is lesson length

### Quiz

#### Difficulty

Rating: 5

The difficulty is now well matched to the learner's level, the answer choices are more reasonable now leaving fewer obvious correct answers

#### Coverage of the lesson's core

Rating: 4

Remaining improvements are weighting (3/6 currently test same fact), gaps (some are untested), and arithmetic (we want to be testing concepts not math).

#### Wording and possible misreadings

Rating: 4

Some hints at correct answers remain, but not to a problematic extent

#### Writing quality

Rating: 5

Improved from c1, every item uses the same makerspace setting and terms, options share one shape and similar length, and no absurd fillers remain. The key's rationales explain each distractor, and q6 accepts several wordings. The one weak spot is q3's rationale, which is accurate but takes two reads; this is acceptable.

#### Alignment with the learning goal

Rating: 4

Most issues fixed, remaining fixes could be ensuring plural parts when a plural is specified, branching out so there is not so much that is just identification, and having more mixed design

### Feedback

#### Useful

Rating: 5

Every verdict and misconception matched the key, and each wrong or partial item names what is right, what is missing and a hint, sometimes using my own correct answer (s2 q4 points back to q2). Both summaries end with one concrete exercise to bring back. Some correct-item feedback is only a confirmation, and s2 q6 refers to s1 as my "first attempt", which may not hold but is acceptable for now.

#### Explains enough

Rating: 5

The issues from c1 of stated corrections and unnamed gaps were fixed

#### Personalized to how I like things explained

Rating: 4

Structure and examples were improved compared to c1. Example coverage, hierarchy depth, and explanation order could still be improved.

### Compared with the previous step

TODO

### What the next step should fix

The c3-split step should fix the following. In the lesson, the length is still a third short (ratio 0.67, about 20 of 30 minutes), because the quality reviewer's word estimate runs 20 to 40 percent high, so the length check needs a real count rather than the model's estimate. The pace and density are still too fast in the retrieval and cost material for a learner who has never called a model from code, some implementation detail strays from the mission's decisions, and four practice questions are too few for 30 minutes. In the quiz, three of six items test the same fact (who owns the control flow) while starting simple and adding autonomy only where tests show the need is untested, items should test concepts rather than arithmetic, and more items should ask for decisions, including mixed designs and more than one part of the assistant when the criterion says "parts", rather than identification. In the grading feedback, examples from my life should appear more often and across the kinds PREFERENCES.md names (outdoor activities never appear), item feedback should use the hierarchy PREFERENCES.md asks for, and the feedback should follow my preferred order of overview, worked example, then open examples. Additionally the remaining hints in the quiz and s2 q6's "first attempt" reference should be addressed if there is time and they are easy, but they are not a priority.
