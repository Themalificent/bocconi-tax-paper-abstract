import sys,re,html,urllib.parse,subprocess,base64
UA='Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0'
def get(u): return subprocess.run(['curl','-sL','-m','30','--compressed','-A',UA,u],capture_output=True).stdout.decode('utf-8','replace')
eng=sys.argv[1]; q=urllib.parse.quote_plus(' '.join(sys.argv[2:])); cl=lambda s:html.unescape(re.sub('<.*?>','',s)).strip()
if eng=='bing':
    o=get('https://www.bing.com/search?q='+q); n=0
    for b in re.findall(r'<li class="b_algo".*?</li>',o,re.S):
        m=re.search(r'<h2[^>]*>.*?<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',b,re.S)
        if not m: continue
        u=html.unescape(m[1]); k=re.search(r'[?&]u=a1([^&]+)',u)
        if k: u=base64.urlsafe_b64decode(k[1]+'='*(-len(k[1])%4)).decode('utf-8','replace')
        p=re.search(r'<p[^>]*>(.*?)</p>',b,re.S); print('-',cl(m[2])[:110],'\n  ',u,'\n  ',cl(p[1])[:260] if p else ''); n+=1
elif eng=='mojeek':
    o=get('https://www.mojeek.com/search?q='+q); n=0
    for m in re.finditer(r'<a class="title"[^>]*href="([^"]+)"[^>]*>(.*?)</a>.*?<p class="s">(.*?)</p>',o,re.S): print('-',cl(m[2])[:110],'\n  ',m[1],'\n  ',cl(m[3])[:260]); n+=1
elif eng=='brave':
    o=get('https://search.brave.com/search?q='+q); n=0
    for m in re.finditer(r'<a href="(https?://[^"]+)"[^>]*class="[^"]*\bl1\b[^"]*"[^>]*>(.*?)</a>',o,re.S): print('-',cl(m[2])[:160],'\n  ',m[1]); n+=1
if not n: print(eng,'none',len(o),cl(o)[:150])
