# Counting repeated calls works; base-case ordering and the two DP properties are shaky

John correctly counted that naive fib(5) computes fib(2) three times, so he understands where repeated work comes from.
He believed only bottom-up computes base cases first (misconception M1), and he described the two DP properties loosely: optimal substructure without "optimal", and overlapping subproblems as "room to cut work".
Next lessons should have him trace top-down and bottom-up himself and name the two properties precisely.

**Evidence:** quiz 0001, submission s1, items q1 (wrong, M1), q2 (correct) and q3 (partial).
