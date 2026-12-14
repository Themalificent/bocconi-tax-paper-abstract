import json,re,sys
for q in json.load(open('raw/index.json')):
    if re.search(sys.argv[1],q['title'] or '',re.I) and (len(sys.argv)<3 or re.search(sys.argv[2],q['min'] or '',re.I)): print(q['house'],q['ses'],int(q['no'] or 0),q['date'],q['min'][:12],'|',q['title'][:110],'|',(q['url'] or '').split('/')[-1].split('?')[0])
