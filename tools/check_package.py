"""Basic checks for a Canvas .imscc: zip integrity, manifest XML, every manifest file present,
well-formed page HTML, no styled-link buttons outside the homepage, and no jump links."""
import re, sys, zipfile
from html.parser import HTMLParser
import xml.dom.minidom as md

path = sys.argv[1]
z = zipfile.ZipFile(path)
problems = []
if z.testzip(): problems.append('zip is damaged')
names = set(z.namelist())
man = z.read('imsmanifest.xml').decode()
md.parseString(man)
problems += [f'missing file: {h}' for h in re.findall(r'href="([^"]+)"', man) if h not in names]
VOID = {'meta', 'img', 'br', 'hr', 'input', 'link'}
for n in sorted(names):
    if not n.endswith('.html'): continue
    s = z.read(n).decode('utf-8')
    stack, errs = [], []
    class P(HTMLParser):
        def handle_starttag(self, t, a):
            if t not in VOID: stack.append(t)
        def handle_endtag(self, t):
            if t in VOID: return
            if stack and stack[-1] == t: stack.pop()
            else: errs.append(t)
    P().feed(s)
    if stack or errs: problems.append(f'{n}: unbalanced tags {stack[-3:]} {errs[:3]}')
    if 'course-home' not in n and re.search(r'<a [^>]*display: inline-block; background-color', s):
        problems.append(f'{n}: styled-link button outside the homepage')
    if re.search(r'href="#(?!")', s): problems.append(f'{n}: jump link')
print('OK' if not problems else '\n'.join(problems))
sys.exit(1 if problems else 0)
