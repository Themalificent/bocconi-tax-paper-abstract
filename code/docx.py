import sys,zipfile,re,xml.etree.ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def walk(p):
    b=E.fromstring(zipfile.ZipFile(p).read('word/document.xml')).find(W+'body')
    for el in b:
        if el.tag==W+'p':
            t=''.join(x.text or '' for x in el.iter(W+'t')).strip()
            if t: yield 'P',t
        elif el.tag==W+'tbl':
            yield 'T',[[ ''.join(x.text or '' for x in c.iter(W+'t')).strip() for c in r.findall(W+'tc')] for r in el.findall(W+'tr')]
if __name__=='__main__':
    for k,v in walk(sys.argv[1]):
        if k=='P': print('P',v[:200])
        else:
            print('TABLE',len(v),'rows; widths',sorted({len(r) for r in v}))
            for r in v[:5]+v[-2:]: print('   ',r)
