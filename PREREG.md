# Pre-registration: the length study

This file is for 598E students, for whom the length study is the required rider, and for 498E students who chose it as their stretch.
Everyone else can ignore it or delete it.

A pre-registration is a claim you write down, with the analysis that will judge it, before you can see the answer.
Its value is that the claim can be wrong in a way anyone can check, and that you cannot bend it afterwards to fit the numbers.
A clear "no difference as large as the one I cared about" scores as well as a confirmation, so you have no reason to hedge.

**Git history is how I will know the order.**
Fill in sections 1 to 4 and commit this file before the first of the eight length-study runs.
`uv run p3 check --final` reads `git log` and confirms that the commit came first.
After that commit, do not edit sections 1 to 4.
If something must change, add a dated entry in section 6 and leave the original as it was.
Section 5 you write at the end, after the runs and the comparisons.

Each section that needs your words ends with a marker line.
Replace that line with your answer; `uv run p3 check --final` fails while one is left.

The design is fixed: two configs, two lengths, two teach-only runs in each cell, on the shared topic.

| | 10 minutes | 60 minutes |
|---|---|---|
| `c1-skills` | 2 runs | 2 runs |
| `final` | 2 runs | 2 runs |

```
uv run p3 bench --config c1-skills --only teach --minutes 10 --repeats 2
uv run p3 bench --config c1-skills --only teach --minutes 60 --repeats 2
uv run p3 bench --config final --only teach --minutes 10 --repeats 2
uv run p3 bench --config final --only teach --minutes 60 --repeats 2
```

The study has no 30-minute cell of its own: its 30-minute point is the ladder's full runs, where `c1-skills` has one full run and `final` two.

After the runs, one blind comparison per length, each pairing only the study's teach-only runs at that length, two pairs each:

```
uv run p3 compare c1-skills final --job teach --teach-only --minutes 10
uv run p3 compare c1-skills final --job teach --teach-only --minutes 60
```

`--teach-only` keeps the ladder's full runs out of the pairing, so every length is paired the same way; the 30-minute point is not compared blind.
These two sessions are your second blind comparison of the project, beside `c0-baseline` against `final`, and you make no other on top.
The numbers for every cell, and the ladder's 30-minute point, come from:

```
uv run p3 report --configs c1-skills,final --teach-only
uv run p3 report --configs c1-skills,final
```

---

## 1. Hypothesis

One or two sentences: as the requested length grows from 10 to 60 minutes, which config loses more quality, in which measure, and why you expect it.
For example: "The single-agent `c1-skills` loses more than `final` as lessons get longer, because one context writing a 60-minute lesson drifts from the plan, so its `teach_facts_correct` falls further from 10 to 60 minutes, and `final` wins more of the blind pairs at 60 minutes than at 10."
It should be something you could be wrong about.

I hypothesize that as the requested length grows from 10 to 60 minutes, c1-skills will fall further short of the requested length than final, so its teach_length_ratio will drop more from 10 to 60 minutes than final's. I expect this because a short lesson is an easy target for one context to hit, while a long lesson is harder to get right in a single pass, and final's split of the teach job into subagents, each writing toward its own part of the lesson, should let it hold its length better as the target grows.

---

## 2. The smallest difference that matters

Choose one primary measure now, so you cannot pick the better one afterwards, and say how large a difference in it would matter to a learner, and why that size.
Call it Δ (delta).

Know what two runs per cell can show before you choose.
There are two blind teach pairs at each length, and even 2 of 2 for one config has a two-sided sign-test p-value of 0.5, so no single length can settle a preference on its own.
Across both lengths there are four pairs: even 4 of 4 gives a p-value of 0.125, and 3 of 4 about 0.625, so no outcome of the blind picks can pass the usual 0.05 line.
They can show you what you saw and why, and not that one config is better in general.
An objective measure, such as `teach_facts_correct` or the judge's level fit, gives two numbers per cell, and you can see a difference only when it is larger than the gap between the two runs, which two runs estimate badly.
A Δ of one fact in ten, on a measure whose two runs already differ by two in ten, is a Δ the study cannot see.
So choose a Δ that is large enough to matter and large enough for two runs to see.

The primary measure I will be using is teach_length_ratio, and the Δ I have selected is a difference of at least 0.23 between the two configs' drops in teach_length_ratio from 10 to 60 minutes. For a learner, 0.23 is almost a quarter of their requested length, about 14 minutes of reading in a 60-minute lesson, which is a significant difference from what they asked for. I also selected this size because the c0-baseline's four runs at 30 minutes varied by 0.115, so as a rule of thumb a difference of double that is unlikely to come from noise alone, though that spread was measured at one length and two runs per cell estimate it only roughly.

---

## 3. The measures

Name each measure you will report, and how you will compute it.
At least these:

- **Your primary measure** from section 2, per cell, as the mean and the range of the two runs.
- **The blind comparison** of `c1-skills` against `final` at each length, one session per length, never across lengths, and `final`'s share of the non-tie picks at each.
- **Length accuracy:** `teach_length_ratio` per cell, the lesson's estimated reading time against the minutes requested.
  It is a rough estimate at 150 words a minute, and a "60-minute" lesson that is really 35 confounds every other measure, so say now what you will do with a cell whose lessons miss their length.
- **Cost against length:** tokens per minute of lesson for each config, and whether `final`'s overhead grows in step with length or faster.
  Say whether you divide by the minutes requested or by the estimated minutes.

The primary measure per cell is teach_length_ratio, computed as the lesson's visible words ÷ 150, divided by the requested minutes, reported as the mean and range of the two runs. I will track each config's drop by taking its mean at 10 minus its mean at 60, then compare the two by taking c1-skills' drop minus final's drop and checking it against Δ = 0.23. The blind comparison at each length will be final's share of the picks that weren't ties, at 10 and at 60 minutes, from p3 compare --reveal. With 2 pairs per length, the possible shares are 0, 0.5 or 1, or none at all if both are ties, so these are read as a direction only. For length accuracy, when a cell misses its length this is the intended measurement, so it doesn't throw off my primary measure, though it can affect the blind picks, which I cover under threats to validity. Some special cases should be considered. For a timeout or missing lesson, the ratio is counted as 0, included in that cell's mean and range, and noted when comparing, knowing that one such run moves the cell's mean by about half. When an overshoot occurs at 10 minutes, the drop is still reported as is, and beside it I will report each cell's distance from 1.0 as a secondary measure that does not decide the result, so a reader can see whether an overshoot drove the drop. Finally, cost against length will be tokens per minute of lesson for each config at each length, divided by the estimated minutes actually delivered, which penalizes a lesson that falls short. A run with no lesson is left out of cost per minute and its tokens are reported separately. To judge whether final's overhead grows in step with length or faster, I will compare final's tokens ÷ c1-skills' tokens at 10 minutes with the same ratio at 60 minutes; if the ratio rises, the overhead grows faster than length.

---

## 4. The analysis, and what each result will mean

The comparison is the change from 10 to 60 minutes in your primary measure, for each config, read against the spread of the two runs.
Write the rule now.
This is the default rule, and you can tighten it, but do not loosen it after you see your numbers.

| The result | I will say |
|---|---|
| the two configs' changes differ by Δ or more in the direction I predicted, and the two runs' ranges at 60 minutes do not overlap | supported |
| they differ by Δ or more in the other direction, and the ranges at 60 minutes do not overlap | contradicted: the opposite holds on these runs |
| they differ by less than Δ | no difference as large as Δ on these runs, with the ranges reported |
| anything else | inconclusive with two runs per cell, and I say so |

Then name the threats to validity you will report (lecture 22): blinding failures (your could-tell share at each length), judge bias toward longer outputs (lecture 24), the rough length estimate, and two runs per cell.
Say which one worries you most for your hypothesis.

I will keep the default rule the same. Potential threats to validity include judge bias, which also covers a shorter lesson losing blind picks because judges favor longer outputs, blinding failures, timeouts at 60 minutes, and two runs per cell, which gives only a rough idea of the spread at each length. The one that worries me the most is the rough length estimate, because counting visible words at 150 a minute treats every word the same, whether it is prose, a figure caption, a table cell or a check-yourself option. If final's pipeline adds more figures, tables and captions than c1-skills, for example through a visual-design subagent, its ratio could rise relative to c1-skills' for reasons that have nothing to do with how long the lesson takes to read, and that would shift the very difference my hypothesis predicts.

---

## 5. Outcome (write this after the fact)

What did each measure show, cell by cell?
Which row of the table in section 4 is it?
Did the lessons meet their lengths, and what did the cost per minute of lesson do?
What would you do next, and what would you want a reader to take from this?

TODO: your outcome.

---

## 6. Amendments

Dated entries only, one per change, each saying what changed and why.
Leave this section as it is if nothing changed.
