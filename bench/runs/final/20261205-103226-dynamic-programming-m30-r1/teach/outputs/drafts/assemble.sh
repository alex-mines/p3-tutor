#!/bin/sh
# Assemble drafts/0001-from-recurrence-to-code.html from the template and section files.
cd "$(dirname "$0")" || exit 1
T=../.claude/skills/teach/references/lesson-template.html
OUT=0001-from-recurrence-to-code.html
echo '<!doctype html>' > $OUT
sed -n '8,122p' $T | sed -e 's/{{MINUTES}}/30/' -e 's/{{OBJECTIVE_ID}}/O2/' -e 's/{{TITLE}}/From recurrence to code: naive, top-down and bottom-up/' >> $OUT
cat >> $OUT <<'EOF'
<body>
<main>

  <header>
    <div class="kicker">Lesson 0001 &middot; 30 minutes</div>
    <h1>From recurrence to code: naive, top-down and bottom-up</h1>
    <p class="lead">By the end of this lesson you can take a given recurrence and implement it three ways: naive recursion, top-down DP with a memo, and bottom-up DP with a table.</p>
    <div class="meta">
      <span>Objective O2: implement a recurrence three ways</span>
      <span>About 30 minutes</span>
      <span>Builds on: what DP is (earlier session)</span>
    </div>
    <div class="box mission">
      <span class="label">Why this matters for you</span>
      <p>The first exam may give you a recurrence in pseudocode and ask questions about it, or ask you to write the pseudocode. Interviews ask for the same translation.</p>
    </div>
  </header>

  <nav class="toc" aria-label="In this lesson">
    <strong>In this lesson</strong>
    <ol>
      <li><a href="#warm-up">Warm-up</a></li>
      <li><a href="#s2">Overview: one recurrence, three implementations</a></li>
      <li><a href="#s3">Naive recursion from a recurrence</a></li>
      <li><a href="#s4">Top-down: add a memo</a></li>
      <li><a href="#s5">Misconception: top-down order</a></li>
      <li><a href="#s6">Bottom-up: choose a fill order, then loop</a></li>
      <li><a href="#s7">Misconception: row-by-row tables</a></li>
      <li><a href="#s8">Worked example: grid paths</a></li>
      <li><a href="#s9">Practice</a></li>
      <li><a href="#summary">Summary</a></li>
      <li><a href="#further">Go further</a></li>
    </ol>
  </nav>

EOF
for n in 01 02 03 04 05 06 07 08 09 10; do cat 0001-sections/$n.html >> $OUT; echo >> $OUT; done
cat >> $OUT <<'EOF'
  <footer class="closing">
    <p>Anything unclear? Ask me in the chat; I can explain any part again, another way, or go deeper.</p>
    <p>A short quiz on this lesson is ready (quiz 0002): ask me for it when you want to check what stuck.</p>
  </footer>

</main>
EOF
sed -n '273,289p' $T >> $OUT
grep -c "<section" $OUT
