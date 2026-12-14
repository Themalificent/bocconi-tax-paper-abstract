"""Download the question index of both houses (titles, dates, ministry, file links) from the Sansad APIs."""
import json,subprocess,sys,concurrent.futures as cf,urllib.parse
def get(u):
    for _ in range(3):
        r=subprocess.run(['curl','-s','-m','120',u],capture_output=True).stdout
        try: return json.loads(r)
        except Exception: pass
    return None
def ls(s):
    out=[];p=1
    while True:
        j=get(f'https://sansad.in/api_ls/question/qetFilteredQuestionsAns?loksabhaNo=18&sessionNumber={s}&pageNo={p}&locale=en&pageSize=1000')
        l=(j[0]['listOfQuestions'] if j else [])
        if not l: break
        out+=[dict(house='LS',ses=s,no=q['quesNo'],title=q['subjects'],min=q['ministry'],date=q['date'],url=q['questionsFilePath'],doc=q['questionsDocPath']) for q in l]
        if len(out)>=j[0]['totalRecordSize']: break
        p+=1
    return out
def rs(s):
    j=get('https://rsdoc.nic.in/Question/Search_Questions?whereclause='+urllib.parse.quote(f'ses_no ={s}')) or []
    return [dict(house='RS',ses=s,no=q['qno'],title=q['qtitle'],min=q['min_name'],date=q['ans_date'],url=q['files'],doc=None,q=q['qn_text']) for q in j]
jobs=[(ls,s) for s in range(2,11)]+[(rs,s) for s in range(265,275)]
with cf.ThreadPoolExecutor(5) as ex: res=list(ex.map(lambda a:a[0](a[1]),jobs))
for j,r in zip(jobs,res): print(j[0].__name__,j[1],len(r),r[0]['date'] if r else '',r[-1]['date'] if r else '')
json.dump(sum(res,[]),open('raw/index.json','w'))
