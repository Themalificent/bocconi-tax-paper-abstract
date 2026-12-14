import sys,re,html
s=open(sys.argv[1],encoding='utf-8',errors='replace').read()
s=re.sub(r'(?is)<(script|style|noscript|svg).*?</\1>','',s)
s=re.sub(r'(?i)</?(p|div|br|tr|li|h\d|table|section)[^>]*>','\n',s); s=re.sub(r'(?i)</t[dh]>',' | ',s)
s=html.unescape(re.sub(r'<[^>]+>','',s)); print(re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t]+',' ',s)))
