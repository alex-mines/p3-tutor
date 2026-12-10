# Review record: lesson 0001, edit-distance traceback (O1, 10 min)

## Length

Plan total word budget: 1,500.

| Section | Budget | Writer reported |
|---|---|---|
| 1 Warm-up | 150 | 142 |
| 2 A cell's value names the move | 300 | 312 |
| 3 Worked example: horse to ros | 300 | 281 |
| 4 Ties | 225 | 238 |
| 5 Backpointers vs re-deriving, cost | 150 | 139 |
| 6 Your turn: sunday to saturday | 225 | 228 |
| 7 Summary and go further | 150 | 161 |

Assembled draft: 1,753 words. Final lesson: 1,726 words, 11.5 min estimate (table cells and figure labels account for part of the overage).

## lesson-facts-reviewer

- Finding: sunday/saturday table row "a" had columns a and t swapped (5,4,4,3,... instead of 5,4,3,4,...). Cause: my typo in the writer's task message. Fixed to the computed row 5,4,3,4,4,4,4,3,4.
- Finding: could not read the two PDFs, so J&M section/figure/exercise numbers, "cost 2", "same row = insertion", source-on-rows, and the CS124 quote were unverified. Not changed: I had extracted both PDFs with pdftotext this session and confirmed each (sec. 2.8, Fig. 2.19 caption, Exercise 2.7, Src\Tar table orientation, CS124 "align each character", Performance slide).
- Finding: Codeforces link returned 403, claim unverified. Changed: removed the link; the community line now names no URL.
- Finding: "rolling two-row fill cannot trace back" ignores Hirschberg. Changed: reworded to "a fill that keeps only the last two rows cannot trace back (space-saving alignment is a later lesson)".
- My own catch during this revision: the ties check's feedback justified the answer by "smallest value", contradicting the misconception box. Rewrote it to the neighbor-plus-cost test, and gave the misconception box a concrete counterexample (verified by brute force over random strings that the smallest-neighbor rule fails when an up/left neighbor ties a matching diagonal).

## lesson-alignment-reviewer

- No MISSION.md / NOTES.md / records: not changed; the learner stated their DP background in the request, and I will ask for the mission at the end of this session.
- Unrecorded jargon (Big-O, rolling fill): Big-O kept (CS master's, states DP comfort); rolling-fill phrase reworded (see above).
- s3/s4 too dense; move backpointer table to Go further: not changed; backpointers vs re-deriving and the cost are part of the objective O1.
- Ambiguous letter-indexed cells: changed; s1 now states "(row letter, column letter)" and that # is the empty prefix.
- s1 and s2 both work cell (e,s): not changed; s2 is the full trace and repeating its first step keeps the trace complete.
- No mission decision named per section: not changed (no mission yet).
- Out-of-scope one-liners: kept as single pointers.
- cat/act three-alignment listing: kept; handling ties is in the objective.
- PREFERENCES examples from student life: not changed for the tables; candidate student-life pairs (debug/deploy, commit/comet, readme/reading, lab2_final/lab2_v2) all have ties and would muddy the unique-path worked example and practice. The warm-up keeps the notes_final rename framing.
- PREFERENCES overview first and bullets: changed; added an overview line in the header and converted the "Why this matters" box to bullets.

## lesson-pedagogy-reviewer

- Answer positions 2,2,3: changed; the s1 check is now a mismatch cell with the correct option first (positions 1,2,3).
- s1 check guessable from equal letters: changed to cell (o,s) = 2, where the diagonal value equals the cell but fails (tempting substitute distractor); verified against the table.
- s4 check: obviously wrong options and fill cost never stated: changed; added "The fill is O(nm) time and space" with CS124 citation, replaced the odd option with "Re-deriving moves, O(nm)".
- Undefined terms: changed; warm-up now defines edit script, unit costs and alignment with gap "-"; s1 defines #; s3 names "tie-break"; practice hint restates left = insert.
- The reviewer cited learner records from bench/own/... outside this workspace (another learner); ignored, since this workspace holds no records and the learner stated their background.
- s4 lacked a concrete example: changed; added cell (e,s) showing backpointer and re-derivation agree.
- Misconception example was generic: changed to the named cat/act cell (c,c).

## lesson-quality-reviewer

- Reading time 12.2 min, over the 11.5 upper tolerance: changed; shortened the header overview to one line, trimmed Go further, cut a repeated rule paragraph in s2 and one sentence in s1; final 11.5 min.
- Labels sum to 10: no change needed.
- Practice label 2 min too short for tracing an 8-move path: changed by giving the first three (match) moves, leaving five moves to trace; label kept at 2 min.
- Also added "(moves below in traceback order, last edit first)" to the ties branches, which listed moves backward without saying so.
