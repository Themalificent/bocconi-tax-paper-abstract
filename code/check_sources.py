"""Checks each quotation in sources.md against the saved source texts, and each link for a live answer."""
import re,glob,subprocess,html,concurrent.futures as cf
n=lambda s:re.sub(r'[^a-z0-9]','',html.unescape(s).lower())
T={f:n(open(f,encoding='utf-8',errors='replace').read()) for f in glob.glob('raw/*.txt')}
m=open('sources.md',encoding='utf-8').read(); body=m.split('## 3.')[0]
for q in [q for l in body.split('\n') for q in re.findall(r'"([^"]{25,})"',l)]:
    for p in q.split(' ... '):
        hit=[f for f in T if n(p) in T[f]]; print('OK ' if hit else 'MISSING',p[:70],'|',hit[:1])
import sys
if 'links' not in sys.argv: sys.exit()
U=sorted(set(re.findall(r'https?://[^\s)<>|;]+',m+open('data.md').read())))
g=lambda u:(subprocess.run(['curl','-sL','-m','90','-A','Mozilla/5.0','-o','/dev/null','-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout,u)
with cf.ThreadPoolExecutor(4) as e:
    for r in e.map(g,U): print(*r)
