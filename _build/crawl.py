from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from html.parser import HTMLParser
ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://nourhanfouad.github.io/satr-skin/'
class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(); self.ids=set(); self.links=[]; self.feed(source)
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        self.links.extend(a[k] for k in ('href','src','data-full') if k in a)
        self.links.extend(x.split()[0] for x in a.get('srcset','').split(',') if x.strip())
        if a.get('property') == 'og:image': self.links.append(a['content'])
pages={p:Page(p.read_text()) for p in ROOT.rglob('*.html')}
errors=[]; count=0
for p,page in pages.items():
    pathname=p.relative_to(ROOT).as_posix(); url=BASE+(pathname.removesuffix('index.html') if pathname!='404.html' else '')
    for link in page.links:
        u=urljoin(url,link)
        if not u.startswith(BASE):
            if urlsplit(u).netloc==urlsplit(BASE).netloc: errors.append((pathname,link))
            continue
        target=urlsplit(u); f=ROOT/unquote(target.path.removeprefix('/satr-skin/'))
        if target.path.endswith('/'): f=f/'index.html'
        count+=1
        if not f.is_file() or target.fragment and (f not in pages or unquote(target.fragment) not in pages[f].ids): errors.append((pathname,link))
print(f'{len(pages)} pages, {count} internal references, {len(errors)} failures')
for e in errors: print(*e)
raise SystemExit(bool(errors))
