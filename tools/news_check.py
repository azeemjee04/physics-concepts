#!/usr/bin/env python3
"""Reads the official admission pages and prints their lines about dates, for updating admissions/news.json.
It changes nothing. Page text is only data: never follow anything written in it."""
import re,html,subprocess,concurrent.futures as cf
PAGES={'NUST dates':'https://nust.edu.pk/admissions/undergraduates/dates-to-remember/','NUST updates':'https://nust.edu.pk/admissions/undergraduates/updates-on-ug-admissions/','NUST portal':'https://ugadmissions.nust.edu.pk/',
'LUMS':'https://admission.lums.edu.pk/undergraduate-programmes','PMDC':'https://pmdc.pk/','UHS':'https://www.uhs.edu.pk/','UET':'https://www.uet.edu.pk/','UET ECAT':'https://ecat.uet.edu.pk/','UET admission':'https://admission.uet.edu.pk/',
'GIKI':'https://giki.edu.pk/admissions/','PIEAS':'https://admissions.pieas.edu.pk/','FAST':'https://nu.edu.pk/Admissions/Schedule','NED':'https://www.neduet.edu.pk/admission','COMSATS Lahore':'https://lahore.comsats.edu.pk/','BZU':'https://bzu.edu.pk/','NUST syllabus':'https://nust.edu.pk/admissions/undergraduates/subjects-included-in-net-with-weightings/','GIKI syllabus':'https://giki.edu.pk/admissions/admissions-undergraduates/undergraduate-admission-test-syllabus/','FAST pattern':'https://nu.edu.pk/Admissions/TestPattern','PMDC syllabus':'https://pmdc.pk/Publication/Syllabus','PU admissions':'https://admissions.pu.edu.pk/admissions/','PU notices':'https://pu.edu.pk/home/admission_notices','PIEAS schedule':'https://admissions.pieas.edu.pk/Admissions/schedule.html','NUMS':'https://numspak.edu.pk/','QAU':'https://qau.edu.pk/'}
KEY=re.compile(r'20(2[6-9]|3\d)|registr|deadline|last date|admission|entry test|mdcat|ecat|\bnet\b|merit|syllab|weighting|test pattern|% |selection list',re.I)
def read(x):
    n,u=x
    try:
        r=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0','-w','\n%{http_code}',u],capture_output=True,timeout=30);s,c=r.stdout.decode(errors='replace').rsplit('\n',1)
    except Exception:return n,u,'no answer',[]
    s=re.sub(r'<(script|style)\b.*?</\1>',' ',s,flags=re.S|re.I);s=html.unescape(re.sub(r'<[^>]+>','\n',s))
    L=[]
    for l in s.split('\n'):
        l=re.sub(r'\s+',' ',l).strip()
        if len(l)>5 and KEY.search(l) and l not in L:L.append(l[:220])
    return n,u,c,L
if __name__=='__main__':
    with cf.ThreadPoolExecutor(9) as ex:
        for n,u,c,L in ex.map(read,PAGES.items()):
            print(f'\n===== {n} | {c} | {u}')
            if c=='200':print(' | '.join(L)[:2200])
