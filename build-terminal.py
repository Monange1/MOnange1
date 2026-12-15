"""Personalize the upstream Typewriter Intro, keeping the project showcase intact."""
from pathlib import Path
import hashlib
import xml.etree.ElementTree as E

NS='http://www.w3.org/2000/svg'
E.register_namespace('',NS)
tag=lambda name:'{'+NS+'}'+name
source=Path('assets/upstream/typewriter-intro.svg')
root=E.fromstring(source.read_text(encoding='utf-8-sig'))
root.set('viewBox','80 40 1040 470');root.set('width','1040');root.set('height','470')
root.set('aria-label','Mikiyas — full-stack developer and AI systems builder. DAGU, GameZone, Jarvis and EDITH.')
slots={'handle':'Monange1','prompt_host':'mk@pc','name':'Mikiyas','role':'full-stack + AI systems',
 'currently_one':'DAGU       / Amharic + English learning',
 'currently_two':'GameZone   / connected venue operations',
 'currently_three':'Jarvis     / AI agents + shared context'}
for parent in root.iter():
 for child in list(parent):
  if child.tag==tag('text') and (child.get('y')=='152' or ''.join(child.itertext())=='## currently'):
   parent.remove(child)
for node in root.iter():
 if node.get('data-slot') in slots:node.text=slots[node.get('data-slot')]
 if node.tag==tag('g') and node.get('font-size')=='14':node.set('font-size','24')
 if node.get('fill')=='#a78bfa':node.set('fill','#39ef86')
 if node.tag==tag('stop') and node.get('stop-color') in ('#1a1238','#0d0820'):node.set('stop-color','#0d1117')
 if node.tag==tag('rect') and node.get('height')=='420':node.set('height','550')
 if node.tag==tag('rect') and node.get('height')=='340':node.set('height','470')
 if node.tag==tag('text'):
  ymap={'112':'132','134':'171','182':'228','224':'268','242':'304','260':'340','290':'398','312':'434','342':'480'}
  if node.get('y') in ymap:node.set('y',ymap[node.get('y')])
  if node.text=='contact --all':node.text='open github.com/Monange1'
  if node.text=='~':node.set('x','236')
  if node.text=='$':node.set('x','256')
  if node.get('x')=='248':node.set('x','286')
  if node.get('y')=='434':
   for c in list(node):node.remove(c)
   node.text='github.com/Monange1'
 if node.tag==tag('rect') and node.get('y')=='330':node.set('x','286');node.set('y','460');node.set('width','14');node.set('height','24')
 if node.tag==tag('rect') and node.get('y')=='358':node.set('y','488')
 if node.tag==tag('line') and node.get('y1')=='358':node.set('y1','488');node.set('y2','488')
 if node.get('transform')=='translate(80,373)':node.set('transform','translate(80,503)')
 if node.tag==tag('text') and node.text=='● connected':node.text='● building'
 # The profile is a terminal-themed introduction, not a fabricated live shell.
 if node.tag==tag('text') and node.get('y')=='63':
  for c in list(node):node.remove(c)
  node.text='~/Monange1 — developer.profile'
  node.set('font-size','14');node.set('letter-spacing','1')
E.ElementTree(root).write('assets/terminal.svg',encoding='utf-8',xml_declaration=False)

p=Path('README.md');old=p.read_text(encoding='utf-8')
start=old.index('## Selected work')
selected=old[start:old.index('</table>',start)+len('</table>')].rstrip()
checksum=hashlib.sha256(selected.encode()).hexdigest()
intro='''<p align="center">
  <a href="#selected-work" title="Explore selected work"><img src="assets/terminal.svg" width="100%" alt="Mikiyas — animated terminal profile. Select to explore DAGU, GameZone, Jarvis and EDITH." /></a>
</p>

<p align="center">
  <b>Full-stack developer. AI systems builder.</b><br>
  Learning platforms, business software, and tools that connect the pieces.
</p>

### `$ cat stack.conf`

<p>
'''
icons={'typescript':'TypeScript','javascript':'JavaScript','react':'React','nodejs':'Node.js','python':'Python',
       'postgresql':'PostgreSQL','mongodb':'MongoDB','sqlite':'SQLite','git':'Git','linux':'Linux'}
for icon,name in icons.items():intro+=f'  <img src="assets/devicon/{icon}.svg" width="40" height="40" alt="{name}" title="{name}" />&nbsp;\n'
intro+='''</p>

React Native / Expo · Browser extensions · PC / VPS integration

---

'''
tail='''

### `$ ls public-projects/`

- **[OrderFlow](https://github.com/Monange1/OrderFlow)** — restaurant orders, kitchen updates, cashier payments, and admin tools.
- **[Resource Booking](https://github.com/Monange1/Resources-Booking-system)** — university room and equipment scheduling.
- **[GameZone Hub Recovery](https://github.com/Monange1/GameZoneHubRepair)** — recovery packages for venue installations.

### `$ cat approach.txt`

```text
Understand the problem.
Reuse what already works.
Build the missing pieces. Test them.
```

[Explore my repositories](https://github.com/Monange1?tab=repositories) · [Design credits](CREDITS.md)
'''
p.write_text(intro+selected+tail,encoding='utf-8')
updated=p.read_text(encoding='utf-8')
after=updated[updated.index('## Selected work'):updated.index('### `$ ls public-projects/`')].rstrip()
assert hashlib.sha256(after.encode()).hexdigest()==checksum,'Selected work was changed'
print('Adapted upstream terminal template. Selected work preserved exactly:',checksum[:12])
