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

- Kind: TODO
- Files: TODO
- Why: TODO

## Major review

**Run:** bench/runs/c2-review/TODO

**Live tries:**

TODO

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

### Compared with the previous step

TODO

### What the next step should fix

TODO
