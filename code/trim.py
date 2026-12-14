"""Context housekeeping on this run's own transcript (allowed by the owner): shorten long old tool outputs."""
import json,os,sys
p=os.environ['CLAUDE_FREEHAND_RUN_DIR']+'/transcript.json'
d=json.load(open(p)); 
msgs=d if isinstance(d,list) else d.get('messages',d)
lim=int(sys.argv[1]) if len(sys.argv)>1 else 0; keep=int(sys.argv[2]) if len(sys.argv)>2 else 2
n=0
for i,m in enumerate(msgs):
    c=m.get('content')
    if isinstance(c,list):
        for b in c:
            if b.get('type')=='tool_result':
                t=b.get('content')
                txt=t if isinstance(t,str) else ''.join(x.get('text','') for x in t if x.get('type')=='text') if t else ''
                if not lim: print(i,len(txt),repr(txt[:60]))
                elif i>1 and i<len(msgs)-keep and len(txt)>lim and 'the paper was about how' not in txt:
                    h=lim*2//3; s=txt[:h]+'\n[... trimmed by me; full text in raw/ or rerun ...]\n'+txt[-(lim-h):]
                    if isinstance(t,str): b['content']=s
                    else: b['content']=[x for x in t if x.get('type')!='text']+[{'type':'text','text':s}]
                    n+=len(txt)-len(s)
if lim: json.dump(d,open(p,'w')); print('trimmed chars',n)
else: print(type(d),len(msgs),list(d.keys()) if isinstance(d,dict) else '')
