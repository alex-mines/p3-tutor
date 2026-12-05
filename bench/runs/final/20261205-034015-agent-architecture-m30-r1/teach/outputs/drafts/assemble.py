import sys, pathlib
root = pathlib.Path(sys.argv[1])
t = (root / ".claude/skills/teach/references/lesson-template.html").read_text(encoding="utf-8").split("\n")
s = lambda n: (root / f"drafts/0001-sections/{n:02d}.html").read_text(encoding="utf-8")
head = "\n".join(t[7:122])
head = head.replace("{{MINUTES}}", "30").replace("{{OBJECTIVE_ID}}", "O3").replace("{{TITLE}}", "Context and memory in an agent")
toc = """
  <nav class="toc" aria-label="In this lesson">
    <strong>In this lesson</strong>
    <ol>
      <li><a href="#warm-up">Warm-up</a></li>
      <li><a href="#s2">What the model sees</a></li>
      <li><a href="#s3">Context grows with every step</a></li>
      <li><a href="#s4">What to keep in context</a></li>
      <li><a href="#s5">What to save between sessions</a></li>
      <li><a href="#s6">Finding the right page</a></li>
      <li><a href="#s7">Common mix-ups</a></li>
      <li><a href="#s8">Worked example</a></li>
      <li><a href="#s9">Your turn</a></li>
      <li><a href="#summary">Summary</a></li>
      <li><a href="#further">Go further</a></li>
    </ol>
  </nav>
"""
one = s(1).split("\n")
out = "<!doctype html>\n" + head + "\n<body>\n<main>\n" + "\n".join(one[:21]) + "\n" + toc + "\n".join(one[21:])
for i in range(2, 11):
    out += "\n" + s(i)
out += "\n</main>\n" + "\n".join(t[272:])
(root / "drafts/0001-context-and-memory.html").write_text(out, encoding="utf-8")
print(out.count("{{"), len(out))
