# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261203-032955-agent-architecture-m30-r1, a quick run

**My thoughts:**

This run is the c2-review tutor before any split, so it is the without side of my first pipeline role. The lesson is accurate and well pitched (facts 6 of 6, level fit 5, and the judge says each term is defined where it first appears), and the reviewers still catch real problems: three of four check-yourself answers were again in position 3 before the pedagogy reviewer moved them. Length is still the main problem my c2 review named: the ratio is 0.671 (3,020 words, 20.1 minutes against 30), the quality reviewer estimated about 3,900 words, about 29 percent high, and the section labels summed to 36 minutes before it reset them, so nothing in the pipeline plans the lesson's length up front. The teach job cost about 1.77M tokens and 6.7 minutes with four reviewers. For this round I want a planner subagent that runs before any writing and outputs a lesson plan: the sections, the minutes and a word budget for each at 150 words a minute, adding up to the requested length, and the mission decision each section serves, which the teach skill then writes against. It should have a maxTurns limit and run once, because the length study will send 60-minute lessons through this pipeline and the teach scenario has a 45-minute limit at every length.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md
- Why: I asked for a planner that runs once before any writing and returns the sections, a word budget and time label for each at 150 words a minute adding up to the requested length, and the mission decision each serves; the teach skill now saves that plan to drafts/ and writes the draft against it, and the planner has maxTurns 12 and no Agent tool.

### Round 2

**Run:** bench/runs/_live/20261203-044851-agent-architecture-m30-r1, an --only run of teach

**My thoughts:**

The planner did its own job but did not fix the length. Its plan had the right budget, 4,500 words over ten sections with labels adding up to 30, but the lesson came out at 2,855 words, a ratio of 0.634 against 0.671 in Round 1, because the writing reached only about 55 to 75 percent of each section's budget (the notes section was planned at 650 words and written at 293). The writer's own estimate ran about 33 percent high (it reported about 3,800 words), and it declined the quality reviewer's extra worked examples because the length was "inside the bench range", so it aimed at the bench's 0.6 cutoff instead of the plan. The labels also drifted from the plan again: the practice label went from 2 to 5 minutes with no words behind it. It cost little, about 1.89M tokens and 7.1 minutes against 1.77M and 6.7, with fewer turns (46 against 67), but level fit fell from 5 to 4, with the judge calling embeddings, BM25 and contextual retrieval dense again. Next I want a section-writer subagent: the teach skill hands it one section of the plan at a time, with that section's word budget, idea, example and practice check, and it writes only that section to its budget, so no single context has to hold the whole lesson's length; the teach skill then assembles the sections into the draft, keeps the plan's labels, and treats the plan's total, not the bench's cutoff, as the target. It needs a maxTurns limit, and each section is written once, because a 60-minute lesson means about a dozen sections inside the 45-minute limit.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/section-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: I asked for a section writer that writes one section of the plan to its word budget so no single context holds the whole lesson's length; the teach skill now starts one writer per plan row (all at once, each written once, maxTurns 10), assembles their fragments with the plan's labels, and treats the plan's total rather than the bench's cutoff as the target.

### Round 3

**Run:** bench/runs/_live/20261203-051341-agent-architecture-m30-r1, an --only run of teach

**My thoughts:**

The section writers helped with what they do: the ratio rose from 0.634 to 0.869 (3,909 words), the closest any lesson has come to the requested length, with facts still 6 of 6 and level fit holding at 4. They still wrote only about 85 percent of the plan (about 3,800 of 4,500 words across the ten fragments), because each writer's own estimate ran about 20 percent high (section 4 reported 610 words and wrote 445). It was expensive: the teach job went from 1.89M to 4.99M tokens and from 7.1 to 9.0 minutes, with 15 subagents, and there were 4 permission denials when the main context tried to assemble the fragments with a Python script through Bash and PowerShell before doing it by hand. The bigger problem is now the quality reviewer: it estimated about 5,400 words, 38 percent above the bench's count, and asked for cuts, so a lesson that was still short got shorter, and the labels drifted from the plan again (practice up to 4 minutes, the worked example down to 2). Every model in this pipeline guesses its word counts, and the guesses run 20 to 40 percent high, so next I want a real word count: a small script under tutor/.claude/ that counts a file's visible words the way the bench does, allowed for the bench in settings.json, which the section writers run on their fragment before they report and the quality reviewer runs on the draft instead of estimating.

**What changed:**

- Kind: other
- Files: tutor/.claude/scripts/word_count.py, tutor/.claude/settings.json, tutor/.claude/agents/section-writer.md, tutor/.claude/agents/lesson-quality-reviewer.md
- Why: I asked for a real word count in place of the models' 20 to 40 percent high estimates; a script counts a file's visible words exactly as the bench does (3,909 on Round 3's lesson, the bench's number), settings.json allows only that script in the shell, the section writers count their fragment and revise once if it is more than 10% off budget, and the quality reviewer counts the draft instead of estimating.

### Round 4

**Run:** bench/runs/_live/20261203-180546-agent-architecture-m30-r1, an --only run of teach

**My thoughts:**

The real word count fixed the cut that hurt Round 3: the quality reviewer ran the script, counted 4,159 words (27.7 minutes), and asked for no cuts, so the ratio rose from 0.869 to 0.927 (4,170 words), the best so far, with facts still 6 of 6 and level fit at 4. Cost barely moved: 5.10M tokens and 9.4 minutes against 4.99M and 9.0. But the section writers mostly did not get to count: 7 of the 9 were denied the shell because they called the script with an absolute path or wrapped it in cd ... && and ||, and the allow rule only matches the exact py .claude/scripts/word_count.py prefix. Those writers went back to estimating, still high (section 3 estimated 800 and wrote 542), so the fragments again total only 86 percent of the plan (3,859 of 4,500). The labels still drift from the plan (practice went from 2 to 5 minutes at the quality reviewer's request), and the main context still assembles by hand after a denied script. Next I want the writers and the reviewer to run the count in the one form the allow rule matches, py .claude/scripts/word_count.py <relative path> from the workspace root, with no absolute paths, no cd, and no fallback chained in the same command, so every writer gets a real count and its one revision.

**What changed:**

- Kind: other
- Files: tutor/.claude/agents/section-writer.md, tutor/.claude/agents/lesson-quality-reviewer.md
- Why: I asked for the count in the one form the allow rule matches, because 7 of 9 writers were denied for absolute paths, cd and chained fallbacks; both agents now give the exact command `py .claude/scripts/word_count.py <relative path>`, forbid absolute paths, cd and chaining, run python3 only as a separate command if py is not found, and estimate (and say so) only if the exact command is denied, without trying other forms.

## Major review

**Run:** bench/runs/c3-split/20261203-212016-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

Every claim, example and figure is right. There are a few minor issues, but nothing unacceptable.

#### Pedagogy

Rating: 4

The practice volume issue was fixed, but the pacing remains weak.

#### Alignment with the learning goal

Rating: 4

The coverage and mission ties were as good or better compared to c2. The implementation drift got smaller, but density in retrieval was unchanged and still flagged by the judge

#### Overall quality

Rating: 4

When compared to c2 the major issue of length was fixed. Longer lessons left in some previous issues and introduced some but they are all minor like fewer figures, and more label drifts.

### Compared with the previous step

TODO

### What the next step should fix

The final step should fix the following in the lesson. The pacing is still the main weakness: the retrieval section is still dense for a learner who has never called a model from code (embeddings, BM25, rank merging and chunk context under a 4-minute label), and the judge flagged it again, so retrieval should be cut back to the decision the mission needs, that the assistant retrieves and that each chunk carries its machine and section, with the pipeline detail left to a later lesson. The implementation drift got smaller but is not gone, so the memory-tool detail in the notes section should be cut to the pattern itself. The section labels drift from the plan when the quality reviewer moves minutes to practice, which leaves sections 3, 5 and 6 reading about a minute longer than their labels, so labels should match each section's counted reading time. The lesson has fewer figures than c2 (one figure and one table), and the growing context in section 4 and the retrieval pipeline in section 7 should each have one. Additionally the minor fact issues (parallel tool calls in recall 2, the missing tool-call tokens in the section 4 check, the summary's 200,000-token rule, and the 4,000-token "window" in practice) and the single source publisher should be addressed if there is time and they are easy, but they are not a priority.
