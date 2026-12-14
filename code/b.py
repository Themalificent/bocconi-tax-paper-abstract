import sys,re,html,subprocess,urllib.parse
for q in sys.argv[1:]:
    o=subprocess.run(['curl','-sL','-m','40','-A','Mozilla/5.0','https://www.bing.com/search?format=rss&count=20&q='+urllib.parse.quote_plus(q)],capture_output=True).stdout.decode('utf-8','replace')
    print('==',q,len(o))
    for i in re.findall(r'<item>(.*?)</item>',o,re.S):
        f=lambda t:html.unescape(html.unescape((re.search(f'<{t}>(.*?)</{t}>',i,re.S) or [0,''])[1])); print('-',f('title')[:110],'|',f('link')[:170],'|',re.sub('<.*?>','',f('description'))[:200])
