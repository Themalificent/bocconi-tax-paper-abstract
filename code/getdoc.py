import json,subprocess,sys,os
for n in sys.argv[1:]:
    for q in json.load(open('raw/index.json')):
        if n in (q['url'] or '') and q.get('doc'):
            f=f"raw/{q['house']}_{n}.docx"; subprocess.run(['curl','-sL','-m','180','-o',f,q['doc']])
            open('raw/urls.tsv','a').write(f"{os.path.basename(f)}\t{q['doc']}\n"); print(f,os.path.getsize(f),open(f,'rb').read(4))
