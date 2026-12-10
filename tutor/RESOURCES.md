# Dynamic Programming: Traceback and Alignment Resources

## Knowledge

- [Book chapter: Jurafsky & Martin, _Speech and Language Processing_ (3rd ed. draft, Jan 2025), ch. 2, section 2.8 "Minimum Edit Distance"](https://web.stanford.edu/~jurafsky/slp3/old_jan25/2.pdf)
  Defines the edit-distance recurrence, backpointers and the backtrace from the final cell; Fig. 2.19 shows a backtrace path with multiple pointers per cell. Use for: the definitions and the canonical intention/execution example (note: its figure uses substitution cost 2).
- [Slides: Jurafsky, Stanford CS124 "Minimum Edit Distance"](https://stanford.edu/class/cs124/lec/med25.pdf)
  Compact slide version: pointer directions (LEFT = insertion, DOWN = deletion, DIAG = substitution/match) and the costs (fill O(nm) time and space, backtrace O(n+m)). Use for: quick recall of the pointer convention and complexity.
- [Notes: Cornell CS4820 "Edit Distance" (2025)](https://courses.cs.cornell.edu/cs4820/2025sp/notes/06-ED.pdf)
  Algorithms-course treatment separating computing the distance from recovering the alignment. Use for: a proof-oriented view. (Seen in search, not yet read.)
- [Notes: CMU 02-713 "Sequence alignment" lecture](https://www.cs.cmu.edu/~ckingsf/class/02713/lectures/lec17-align.pdf)
  Frames edit distance as a lowest-cost alignment and traceback as part of DP design. Use for: the bioinformatics generalization (Needleman-Wunsch). (Seen in search, not yet read.)

## Wisdom (Communities)

- Codeforces (competitive-programming site; problem blogs and editorials)
  Use for: reconstruction problems that ask for the sequence, not just its value, e.g. the JOISC 2020 thread at https://codeforces.com/blog/entry/143122 (seen in search, not read).
- Local: classmates and office hours in the learner's CS courses
  Use for: comparing traceback implementations and tie-breaking conventions.

## Gaps

- Linear-space traceback (Hirschberg's algorithm): no source read yet.
