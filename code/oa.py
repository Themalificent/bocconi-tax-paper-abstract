import sys,json,subprocess,urllib.parse
q=' '.join(sys.argv[1:])
o=subprocess.run(['curl','-s','-m','60','https://api.openalex.org/works?per-page=12&search='+urllib.parse.quote(q)],capture_output=True,text=True).stdout
for w in json.loads(o).get('results',[]):
    a=w.get('abstract_inverted_index') or {}; pos=sorted((p,k) for k,v in a.items() for p in v); ab=' '.join(k for _,k in pos)[:330]
    print('-',w['publication_year'],w['cited_by_count'],(w['title'] or '')[:120],'|',', '.join(x['author']['display_name'] for x in w['authorships'][:4]),'|',((w.get('primary_location') or {}).get('source') or {}).get('display_name'),'|',w.get('doi'),'\n    ',ab)
