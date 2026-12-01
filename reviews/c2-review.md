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
