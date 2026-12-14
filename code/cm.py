import subprocess,json,re,urllib.parse,time
S="Andhra Pradesh|Arunachal Pradesh|Assam|Bihar|Chhattisgarh|Goa|Gujarat|Haryana|Himachal Pradesh|Jharkhand|Karnataka|Kerala|Madhya Pradesh|Maharashtra|Manipur|Meghalaya|Mizoram|Nagaland|Odisha|Punjab|Rajasthan|Sikkim|Tamil Nadu|Telangana|Tripura|Uttar Pradesh|Uttarakhand|West Bengal".split('|')
for s in S:
    t='List of chief ministers of '+s
    if s=='Punjab': t='List of chief ministers of Punjab, India'
    u='https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='parse',page=t,prop='wikitext|revid',format='json',redirects=1))
    for k in range(4):
        o=subprocess.run(['curl','-s','-m','40','-A','research-notes/1.0 (academic use)',u],capture_output=True,text=True).stdout
        try: j=json.loads(o)['parse']; break
        except Exception: time.sleep(5); j=None
    if not j: print(s,'FAIL',o[:100]); continue
    w=j['wikitext']['*']; open(f'raw/wiki_cm_{s.replace(" ","_")}.txt','w').write(w)
    open('raw/urls.tsv','a').write(f'wiki_cm_{s.replace(" ","_")}.txt\thttps://en.wikipedia.org/w/index.php?title={urllib.parse.quote(j["title"])}&oldid={j["revid"]}\n')
    time.sleep(1)
    rows=re.split(r'\n\|-',w)
    print('##',s)
    for r in rows:
        if re.search(r'\b(20(19|2\d))\b',r) and re.search(r'\d{1,2} \w+ 20|\w+ \d{1,2}, 20|\{\{dts',r):
            c=re.sub(r'<ref.*?</ref>|<ref[^>]*/>|\[\[File:[^\]]*\]\]|\{\{(Efn|efn|sfn)[^}]*\}\}','',r,flags=re.S); c=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',c); c=re.sub(r'(rowspan|colspan|style|scope|align|bgcolor|class|width)\s*=\s*("[^"]*"|\S+)','',c); c=re.sub(r"<[^>]+>|'''?|\s+",' ',c); c=re.sub(r'(\| *)+','| ',c)
            print('  ',c[:210])
