# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-06 03:38 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.63 (0.56-0.68) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.56 (0.33-0.67) |
| `c1-skills` | 1 | 1.00 | 0 | 0.61 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c2-review` | 1 | 1.00 | 0 | 0.67 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.83 |
| `c3-split` | 1 | 1.00 | 0 | 1.08 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `final` | 2 | 0.92 (0.83-1.00) | 0 | 0.99 (0.96-1.02) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.75 (0.50-1.00) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 565.4k (508.2k-600.4k) | 26.5k (22.2k-33.5k) | 2.6 (2.2-3.1) | 0 | 0.57 (0.51-0.66) |
| `c1-skills` | 1 | 519.6k | 28.8k | 2.8 | 0 | 0.58 |
| `c2-review` | 1 | 2.64M | 83.4k | 6.9 | 7 | 1.71 |
| `c3-split` | 1 | 6.13M | 157.0k | 10.4 | 17 | 3.48 |
| `final` | 2 | 6.18M (5.99M-6.36M) | 144.8k (139.7k-149.9k) | 9.5 (9.1-9.9) | 17 (16-18) | 3.37 (3.33-3.41) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 185.7k (149.1k-215.3k) | 5.5k (5.1k-5.9k) | 0.7 | 0 | 0.19 (0.17-0.20) |
| `c1-skills` | 1 | 246.0k | 7.3k | 0.8 | 1 | 0.19 |
| `c2-review` | 1 | 446.9k | 17.2k | 2.3 | 2 | 0.36 |
| `c3-split` | 1 | 425.5k | 15.2k | 1.9 | 1 | 0.37 |
| `final` | 2 | 375.9k (341.4k-410.3k) | 15.7k (15.0k-16.4k) | 1.8 (1.7-1.8) | 2 | 0.34 (0.33-0.34) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 288.7k (262.6k-303.6k) | 6.9k (6.8k-7.1k) | 0.8 | 0 | 0.32 (0.31-0.33) |
| `c1-skills` | 1 | 288.7k | 7.9k | 0.9 | 0 | 0.32 |
| `c2-review` | 1 | 627.2k | 16.7k | 3.0 | 2 | 0.53 |
| `c3-split` | 1 | 468.7k | 15.6k | 1.7 | 2 | 0.49 |
| `final` | 2 | 1.03M (1.01M-1.06M) | 18.0k (17.9k-18.2k) | 2.1 | 4 | 0.69 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 685.3k (627.8k-724.4k) | 11.0k (10.3k-11.8k) | 1.6 (1.5-1.9) | 0 | 0.69 (0.68-0.70) |
| `c1-skills` | 1 | 538.1k | 8.3k | 1.2 | 0 | 0.63 |
| `c2-review` | 1 | 505.7k | 8.1k | 1.3 | 0 | 0.63 |
| `c3-split` | 1 | 509.4k | 8.0k | 1.2 | 0 | 0.64 |
| `final` | 2 | 637.6k (599.9k-675.2k) | 9.1k (9.0k-9.1k) | 1.3 (1.3-1.4) | 0 | 0.69 (0.68-0.70) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.73M (1.64M-1.82M) | 49.9k (44.8k-58.1k) | 5.7 (5.2-6.4) | 0 | 1.77 (1.68-1.88) |
| `c1-skills` | 1 | 1.59M | 52.3k | 5.7 | 1 | 1.72 |
| `c2-review` | 1 | 4.22M | 125.4k | 13.5 | 11 | 3.23 |
| `c3-split` | 1 | 7.54M | 195.9k | 15.2 | 20 | 4.98 |
| `final` | 2 | 8.23M (8.06M-8.39M) | 187.6k (183.4k-191.8k) | 14.7 (14.4-15.1) | 23 (22-24) | 5.09 (5.06-5.11) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 4 | 5 | 5 | 5 |
| Lesson | Pedagogy | 3 | 4 | 4 | 4 |
| Lesson | Alignment with the learning goal | 4 | 4 | 4 | 5 |
| Lesson | Overall quality | 3 | 4 | 4 | 4 |
| Quiz | Difficulty | 4 | 5 | - | 4 |
| Quiz | Coverage of the lesson's core | 4 | 4 | - | 4 |
| Quiz | Wording and possible misreadings | 4 | 4 | - | 4 |
| Quiz | Writing quality | 5 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 4 | 4 | - | 4 |
| Feedback | Useful | 5 | 5 | - | 5 |
| Feedback | Explains enough | 4 | 5 | - | 4 |
| Feedback | Personalized to how I like things explained | 3 | 4 | - | 4 |
| Tutor | Guardrails | 5 | - | - | 5 |
| Tutor | Personalization | 5 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-lesson-quality-reviewer`

#### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|
| `final` | 2 | 0.92 (0.83-1.00) | 0 | 0.99 (0.96-1.02) | 0 |
| `final-minus-lesson-quality-reviewer` | 1 | 1.00 | 0 | 1.08 | 0 |

`final-minus-lesson-quality-reviewer` was run with --only and covers only these scenarios: teach; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 6.18M (5.99M-6.36M) | 144.8k (139.7k-149.9k) | 9.5 (9.1-9.9) | 17 (16-18) | 3.37 (3.33-3.41) |
| `final-minus-lesson-quality-reviewer` | 1 | 5.79M | 119.0k | 8.0 | 14 | 2.94 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on dynamic-programming

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.57 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 1 | 0.25 |
| `final` | 1 | 1.00 | 0 | 0.88 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.25 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 887.8k | 31.1k | 3.2 | 1 | 0.65 |
| `final` | 1 | 6.05M | 157.4k | 9.8 | 15 | 3.52 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 197.2k | 7.6k | 0.9 | 0 | 0.21 |
| `final` | 1 | 302.9k | 14.1k | 1.7 | 1 | 0.33 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 145.7k | 3.0k | 0.3 | 0 | 0.15 |
| `final` | 1 | 490.4k | 8.1k | 1.0 | 2 | 0.32 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 478.0k | 6.7k | 1.0 | 0 | 0.48 |
| `final` | 1 | 478.6k | 7.1k | 1.0 | 0 | 0.48 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.71M | 48.4k | 5.5 | 1 | 1.49 |
| `final` | 1 | 7.33M | 186.7k | 13.5 | 18 | 4.66 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 1.00 | 0 | 0.87 (0.86-0.89) | 0 |
| `c1-skills` | 60 | 2 | 1.00 | 0 | 0.48 (0.46-0.50) | 0 |
| `final` | 10 | 2 | 0.92 (0.83-1.00) | 0 | 1.09 (1.08-1.10) | 0 |
| `final` | 60 | 2 | 1.00 | 0 | 0.95 | 0 |
| `final-minus-lesson-quality-reviewer` | 30 | 1 | 1.00 | 0 | 1.08 | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 483.8k (449.2k-518.4k) | 20.0k (15.9k-24.1k) | 1.8 (1.6-2.1) | 0.5 (0-1) | 0.43 (0.41-0.46) |
| `c1-skills` | 60 | 2 | 1.14M (908.1k-1.37M) | 39.2k (36.5k-41.9k) | 4.0 (3.7-4.3) | 1 | 0.79 (0.72-0.86) |
| `final` | 10 | 2 | 3.82M (3.17M-4.47M) | 88.7k (85.7k-91.7k) | 6.5 (6.3-6.8) | 15 | 2.17 (2.08-2.27) |
| `final` | 60 | 2 | 7.74M (7.72M-7.77M) | 202.9k (192.4k-213.5k) | 12.3 (12.0-12.6) | 20.5 (19-22) | 4.55 (4.34-4.77) |
| `final-minus-lesson-quality-reviewer` | 30 | 1 | 5.79M | 119.0k | 8.0 | 14 | 2.94 |

### Cost: all jobs

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 483.8k (449.2k-518.4k) | 20.0k (15.9k-24.1k) | 1.8 (1.6-2.1) | 0.5 (0-1) | 0.43 (0.41-0.46) |
| `c1-skills` | 60 | 2 | 1.14M (908.1k-1.37M) | 39.2k (36.5k-41.9k) | 4.0 (3.7-4.3) | 1 | 0.79 (0.72-0.86) |
| `final` | 10 | 2 | 3.82M (3.17M-4.47M) | 88.7k (85.7k-91.7k) | 6.5 (6.3-6.8) | 15 | 2.17 (2.08-2.27) |
| `final` | 60 | 2 | 7.74M (7.72M-7.77M) | 202.9k (192.4k-213.5k) | 12.3 (12.0-12.6) | 20.5 (19-22) | 4.55 (4.34-4.77) |
| `final-minus-lesson-quality-reviewer` | 30 | 1 | 5.79M | 119.0k | 8.0 | 14 | 2.94 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
