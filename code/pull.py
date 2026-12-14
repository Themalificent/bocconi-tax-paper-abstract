"""pull.py NAME... : fetch parliament answers by file name from the index into raw/ and print text"""
import json,sys,subprocess,os
idx={ (q['url'] or '').split('/')[-1].split('?')[0]:q for q in json.load(open('raw/index.json'))}
for n in sys.argv[1:]:
    q=idx[n]; f='raw/'+q['house']+'_'+n
    if not os.path.exists(f):
        subprocess.run(['curl','-sL','-m','180','--retry','2','-o',f,q['url']])
        open('raw/urls.tsv','a').write(f"{os.path.basename(f)}\t{q['url']}\n")
    if not os.path.exists(f+'.txt'):
        subprocess.run(['/mnt/c/Program Files/Git/mingw64/bin/pdftotext.exe','-table','-enc','UTF-8',f,f+'.txt'],stderr=subprocess.DEVNULL)
    t=open(f+'.txt',encoding='utf-8',errors='replace').read() if os.path.exists(f+'.txt') else ''
    print(f, q['date'],q['title'].strip(),len(t.split()),'words')
