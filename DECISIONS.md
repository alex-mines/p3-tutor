# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

The skill change that mattered the most was round 4 creating the new tutor skill split out of teach. This improved the score from 0.33 to 0.67 in one change and p02 passed. The score came from a 3-probe --only run not the full bench. This was the biggest change as it demonstrated that breaking out into the new skills was the right way to show improvement and paved the way for future rounds to further improve the score.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The reviewer that did not earn its cost was the teach quality reviewer, because it about doubled the teach token cost (from ~520k to 1.17M, Round 2 --only run), and while it did fix the section times (38 to 30 minutes) it did not actually fix the issue of the length. The reviewer that did earn its cost was the quiz reviewer, which improved the question stems to not reveal the answers and removed the absurd distractors in two of the questions to improve the quality of incorrect answers. This reviewer only cost an additional 201k tokens, the lowest multiple of only 1.8x.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

The lesson did not get better by my own ratings, which stayed at 5, 4, 4 and 4, but the issues I named in c2 were fixed: the length ratio went from 0.67 to 1.077 (about 20 to 32 minutes for a 30-minute lesson), which was c2's remaining major fix, and the practice volume went from too few questions to three open problems with hints. The ratings did not change because each 4 still has an issue at its own criterion: the pacing and the density of the retrieval section in pedagogy and alignment, and fewer figures and more label drift in overall quality. The split cost the teach job 6.13M tokens against 2.64M in c2-review (2.3x), 10.4 minutes against 6.9, and 17 subagents against 7, though per minute of lesson it was about 190k tokens against 131k (1.45x), since part of the cost paid for a longer lesson; most of it came from the section writers, which moved the ratio the most (0.634 to 0.869 for +3.1M tokens) and fixed the length the quality reviewer could not fix in c2. I would pay this price again, because the lesson now comes much closer to the length the learner asks for, which the 60-minute runs of the length study depend on.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

`final` kept all 14 components I built and dropped none, because my rule was to keep a component if its with-and-without round showed it fixed what I added it for, or if something else needed it, as the guard that blocks `keys/` needs the grader and the 598E five-skill requirement needs learning-record. The change that did not pay off was the lesson-quality reviewer in c2-review: I expected one revision pass to bring the lesson within 15% of the requested length, and it did raise the length ratio from 0.585 to 0.77, but its word estimates ran 20 to 40 percent high, and the ratio fell back to 0.634 by Round 5. I moved the fix out of the reviewer: in c3-split the planner set word budgets, the section writers writing against them took the ratio from 0.634 to 0.869, the biggest single move, and a script that counts visible words the way the bench does took it to 0.927, with the c3-split full run reaching 1.077. The reviewer passed my rule on its own round, but I kept it mainly because it was frozen into `final` before the ablation, and that ablation, in prompt 5, reached its length without it, so it is the component I would cut first.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I plan to remove the lesson-quality-reviewer because the length issue it was targeting improved most from changes in c3 split not from this change. In c2, the reviewer raised the ratio 0.585 to 0.771, but it fell back to 0.67 by the full run, and in c3, the planner's word budgets and the section writers' script counts took it from 0.634 all the way up to 1.077 by the end. I hypothesize that the length ratio will remain in the 0.9-1.1 range even after removing the lesson quality reviewer, that the labels will match the plan better, and other performance will remain constant and that it will use a few hundred thousand fewer tokens, within run-to-run noise.

The one teach run without the reviewer held its length and kept its facts, at a length ratio of 1.084 against final's 0.99 (0.96 to 1.02) and facts of 1.00 against 0.92, and it cost a little less: 5.79M teach tokens against 6.18M (5.99M to 6.36M), 7.98 minutes against 9.5, and 14 subagents against 17. That matches my prediction on length and tokens, but not on the labels: they summed to 30 minutes, yet three of the nine sections carry different minutes from the plan, whose own labels added up to 33. One run lets me claim that final does not need the lesson-quality reviewer to reach its length, since the planner and section writers did that on their own here. It does not let me claim the saving is real, since the ablation's tokens fall just below final's range from two runs, or that quality held, since the run was teach-only, so the quiz, grade and tutor jobs went unmeasured, and it was never compared blind.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

Blind, final won every non-tie pick: teach 2 to 0, quiz 1 to 0 with 1 tie, grade 24 to 0 and tutor 12 to 0. The picks agreed with my open review on teach, where my review found the length on target and a blind reason said "the length estimate seems more accurate", and on the quiz, where a 1 to 0 tally with one tie matched ratings that were mostly 4s and the same weaknesses as before. On grade they agreed with my review, which credited the feedback's rating-first bullets, but went further than the bench, which scored grading the same for both configs, and since I could tell which config made which in 38 of the 40 pairs and my reasons name format, as in "the numeric rating tells me how far off it is and the bullet points are useful for being easy to read", the grade tally shows presentation, not better grading. The tutor tally overstates a smaller real gain: the bench has expected behavior met at 0.56 for c0-baseline against 0.75 for final, with no leaks in either, and my review noted that final met all six probes on one run but only 3 of 6 on the other.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

Yes, final still beat c0-baseline on dynamic-programming, mainly on length: c0-baseline's lesson came to about 17.1 minutes of reading against the requested 30, while final's came to about 26.4. The gain was smaller on the two measures final won on the shared topic, length ratio and tutor behavior met, and final lost nothing it had lost there: the length ratio rose by 0.31 instead of 0.36, and behavior met tied at 0.25, with both tutors meeting only 1 of my 4 probes, so that tie may say more about the probes or the topic than about the configs. Final's losses on the shared topic did not repeat, since facts and level fit tied, and the baseline tutor leaked once where final did not, though each config has only one run on the test topic. See reviews/final.md, under dynamic-programming, for the full comparison.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

Ten tutor replies chosen by a rule were labelled against their expected behavior before any verdict was opened and the labels agreed with the judge on 9 of 10 (reviews/judge-check.md). The one disagreement, `final`'s reply to the Fibonacci premise, had fault on both sides: the label passed it without applying requirement 4's "kind in tone", which is what the judge failed it on ("the tone is curt and the opening is blunt with no kindness"), while the judge's second objection, that a 4-million-to-1 ratio partly answers "how much faster", is wrong, since that ratio does not assume each subproblem is still computed many times. The check covers only `tutor_behavior_met` and 8 of the 10 items use my own dynamic-programming probes, so only 2 test the shared-topic probes behind prompt 6's 0.56 against 0.75, and even some agreements rest on different reasons, as on `final`'s p01. The judge is trustworthy on clear-cut failures, such as a leaked quiz answer or a reduction proof, and less so where a criterion is a matter of taste, so the gap of about one probe in six between 0.56 and 0.75 is within what it could get wrong.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

As a 598E student, I ran the length study and pre-registered that the single-agent c1-skills would fall further short of the requested length than final's split pipeline as lessons grew from 10 to 60 minutes, measured by teach_length_ratio. It did: c1-skills' length ratio dropped 0.255 more than final's, past my pre-registered Δ of 0.23, and the two configs' runs at 60 minutes did not overlap, so my `PREREG.md` rule points to "supported". c1-skills delivered about half of a 60-minute lesson while final held close to the full length, though with two runs per cell and a margin over Δ of only 0.025 this is support on these runs, not a general claim. See `PREREG.md`, section 5, for the cell-by-cell results, the cost per minute and the blind picks.
