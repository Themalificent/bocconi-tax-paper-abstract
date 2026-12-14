import sys,re,html,urllib.parse,subprocess
q=' '.join(sys.argv[1:])
o=subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0','--data-urlencode','q='+q,'https://html.duckduckgo.com/html/'],capture_output=True,text=True).stdout
for m in re.finditer(r'class="result__a" href="([^"]+)">(.*?)</a>(.*?)(?=class="result__a"|\Z)',o,re.S):
    u=html.unescape(m[1]); k=re.search(r'uddg=([^&]+)',u)
    if k:u=urllib.parse.unquote(k[1])
    s=re.search(r'result__snippet"[^>]*>(.*?)</a>',m[3],re.S)
    print('-',html.unescape(re.sub('<.*?>','',m[2])),'\n  ',u,'\n  ',html.unescape(re.sub('<.*?>','',s[1])) if s else '')
if 'result__a' not in o: print('NO RESULTS',len(o),o[:300])
