import re
t = open('.claude/skills/teach/references/lesson-template.html', encoding='utf-8').read().split('\n')
head = '\n'.join(t[7:124])
head = head.replace('{{MINUTES}}', '30').replace('{{OBJECTIVE_ID}}', 'O3').replace('{{TITLE}}', 'Context and memory in an agent')
tail = '\n'.join(t[272:])
toc = '''
  <nav class="toc" aria-label="In this lesson">
    <strong>In this lesson</strong>
    <ol>
      <li><a href="#warm-up">Warm-up</a></li>
      <li><a href="#s2">Overview map: three kinds of memory</a></li>
      <li><a href="#s3">Tokens and the context window</a></li>
      <li><a href="#s4">What is kept between steps</a></li>
      <li><a href="#s5">Context rot and keeping context lean</a></li>
      <li><a href="#s6">Memory between sessions: notes</a></li>
      <li><a href="#s7">Retrieval for long manuals</a></li>
      <li><a href="#worked">Worked example</a></li>
      <li><a href="#practice">Practice: three open problems</a></li>
      <li><a href="#summary">Summary</a></li>
      <li><a href="#further">Go further</a></li>
    </ol>
  </nav>

'''
def sec(n):
    return open('drafts/0001-sections/%s.html' % n, encoding='utf-8').read()
out = '<!doctype html>\n' + head + '\n' + sec('01') + toc
for n in ['02', '03', '04', '05', '06', '07', '08', '09', '10']:
    out += sec(n) + '\n'
out += '</main>\n' + tail
open('drafts/0001-context-and-memory-in-an-agent.html', 'w', encoding='utf-8', newline='\n').write(out)
print(len(out), '{{' in out)
