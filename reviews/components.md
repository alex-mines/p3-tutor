# Components

One entry for every skill and every subagent you built, from `c1-skills` to `final`, including the ones you dropped, even one you took out again before any snapshot.
The heading is the skill's folder name or the subagent's `name` from its frontmatter, and `reviews/README.md` says what each field holds.
Replace the empty entry at the bottom with your first component, and copy it for each one after that.
Claude Code may fill in Kind, Step added, and With and without; Purpose, Review and Kept in final are yours.

<!--
An example of a finished entry:

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: My c1 review found two quiz items that could be read two ways (q2 and q4) and one whose correct option repeated the stem; a reviewer with a fresh context reads the draft the way a learner will, which the quiz skill writing its own items cannot do, so it is a subagent and not a step in the skill.
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: Without it, q2 asked which design "is better" with no criterion; with it, every stem names its criterion and the reviewer's record shows two items flagged and fixed in one pass, for about 0.6M more tokens per quiz, which I think a quiz is worth, because a misread item teaches the wrong thing.
- Kept in final: yes
-->

### teach

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: none in a round: teach ships in c0-baseline, so every run has it; reviews/c1-skills.md, Rounds 1 to 3 changed it, and Rounds 4 to 6 moved the tutor, quiz and grade jobs out of it
- Review: TODO
- Kept in final: yes, because it is the only skill that does the lesson job and it runs the planner, section writers and reviewers. After the tutor, quiz and grade jobs moved out of it, the `final` lesson I reviewed had 6 of 6 facts correct and a length ratio of 1.02 (run 20261204-231009).

### tutor

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 4 (without) and Round 5 (with)
- Review: TODO
- Kept in final: yes, because splitting it out of teach raised the tutor probe score from 0.33 to 0.67 and p02 passed (c1-skills Round 5, a 3-probe run). In `final` it had no leaks and met 6 of 6 probes in the run I reviewed, although the other full run met only 3 of 6, so it still needs work.

### quiz

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 5 (without) and Round 6 (with)
- Review: TODO
- Kept in final: yes, because giving quiz writing its own skill came with the tutor probes going from 0.67 to 1.00, and the quiz job scored 1.00 key agreement with no ambiguous items, where the first live run had 0.80 and one ambiguous item (c1-skills Round 6). It held 1.00 key agreement in my `final` review.

### grade

- Kind: skill
- Step added: c1-skills
- Purpose: TODO
- With and without: reviews/c1-skills.md, Round 6 (without) and bench/runs/c1-skills/20261120-231931 (with)
- Review: TODO
- Kept in final: yes, because grading is its own job with its own guide, and it hands grading to the grader, which reads the key itself, and the feedback to the grade-reviewer. In the `final` run I reviewed all 12 verdicts and all 5 misconceptions matched with no false "wrong" verdicts.

### lesson-quality-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: yes, because it was in `final` when I froze it and it checks the finished lesson's length with a real word count, but it is the component I would cut first. It raised the length ratio from 0.585 to 0.77 (c2-review Round 2) without fixing length for good, and the one ablation run without it still reached 1.084 with 6 of 6 facts at 5.79M teach tokens against 6.36M and 5.99M for `final`.

### lesson-pedagogy-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: yes, because it moved the check-yourself answers from three of four in position 3 to positions 2, 2, 1 and 3 and got eight undefined terms defined or replaced (c2-review Round 3). In the `final` run it was still rewriting guessable distractors in four sections.

### lesson-facts-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 3 (without) and Round 4 (with)
- Review: TODO
- Kept in final: yes, because it took caching from 0 mentions to 4 and corrected a worked-example number (c2-review Round 4), though it was the most expensive reviewer to add, taking the teach job from 1.21M to 2.01M tokens. In the `final` run it still caught unsupported claims, such as the 4-characters-per-token rule having no source.

### lesson-alignment-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 4 (without) and Round 5 (with)
- Review: TODO
- Kept in final: yes, because it cut BM25, embeddings and extra compaction detail and tied sections to the mission decisions they serve (c2-review Round 5). The cuts lowered the length ratio from 0.71 to 0.634 at the time, which the section writers later made up, and my `final` Alignment rating is 5.

### quiz-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 5 (without) and Round 6 (with)
- Review: TODO
- Kept in final: yes, because it stopped q2 and q3 from stating their own answers and added an item that asks for a reason, with key agreement staying at 1.00 (c2-review Round 6). It was cheap next to the lesson reviewers (the quiz job went from 162k to 420k tokens), although some hints still get through in `final`.

### grade-reviewer

- Kind: subagent
- Step added: c2-review
- Purpose: TODO
- With and without: reviews/c2-review.md, Round 6 (without) and bench/runs/c2-review/20261201-200226 (with)
- Review: TODO
- Kept in final: yes, because it turned prose feedback into short bullets with the rating first, added examples I relate to and changed stated corrections into hints, without changing any verdict (the `final` grade review records). My Explains enough and Personalized ratings are 4, so outdoor examples and my explanation order are still missing.

### lesson-planner

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: yes, because the section writers write against its word budgets and mission decisions. On its own it did not fix length (0.671 to 0.634, c3-split Round 2), and in `final` it also keeps named techniques out of the lesson, which removed the retrieval density I flagged in c3.

### section-writer

- Kind: subagent
- Step added: c3-split
- Purpose: TODO
- With and without: reviews/c3-split.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: yes, because it moved the length ratio the most, from 0.634 to 0.869 (c3-split Round 3), and writing against a real word count later brought it to 1.077. It is the most expensive part of the pipeline (teach went from 1.89M to 4.99M tokens when it was added), but I would pay that again for a lesson close to the requested length.

### grader

- Kind: subagent
- Step added: final
- Purpose: TODO
- With and without: reviews/final.md, Round 1 (without) and Round 2 (with)
- Review: TODO
- Kept in final: yes, because the guard blocks `keys/` in the main conversation, so grading needs a subagent the guard allows to read the key. With it verdict agreement and misconception hits stayed at 1.00 and the main conversation never touched `keys/` (final Round 2).

### learning-record

- Kind: skill
- Step added: final
- Purpose: TODO
- With and without: reviews/final.md, Round 2 (without) and Round 3 (with)
- Review: TODO
- Kept in final: yes, because it defines the record format and the `NOTES.md` update in one place for teach, tutor and grade, and it meets the 598E five-skill requirement. It broke the tutor reply in p03 at first (0.00, final Round 4), and the fix restored it to 1.00 (Round 5); it does not fix anything my reviews flagged.
