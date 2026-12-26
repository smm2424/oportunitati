#!/usr/bin/env python3
"""Proba de acces din GitHub Actions: ce site-uri publice de finanțări răspund de aici (doar citire)."""
import json, re, ssl, time, urllib.request, http.cookiejar
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
T=['https://www.cultura.ro/','https://cultura.ro/','https://www.cultura.ro/feed/','https://cultura.ro/feed/','https://cultura.ro/wp-json/wp/v2/posts?per_page=10&_fields=id,date,link,title',
'https://www.cultura.ro/wp-json/wp/v2/posts?per_page=10&_fields=id,date,link,title','https://www.cultura.ro/finantari','https://cultura.ro/category/finantari/','https://cultura.ro/bugetul-pentru-cultura-creste/',
'https://www.afcn.ro/','https://www.afcn-proiecte.ro/apel-finantare.html','https://www.afcn-proiecte.ro/','https://www.afcn.ro/finantari.html',
'https://centruldeproiecte.ro/feed/','https://centruldeproiecte.ro/wp-json/wp/v2/posts?per_page=10&_fields=id,date,link,title','https://centruldeproiecte.ro/finantari/','https://centruldeproiecte.ro/wp-json/wp/v2/types',
'https://timcultura.cjtimis.ro/','https://timcultura.cjtimis.ro/feed/','https://timcultura.cjtimis.ro/wp-json/wp/v2/posts?per_page=10&_fields=id,date,link,title','https://www.cjtimis.ro/','https://www.ccajt.ro/','https://ccajt.ro/feed/',
'https://www.primariatm.ro/','https://www.ghiroda.ro/','https://primariaghiroda.ro/','https://comunaghiroda.ro/','https://www.primaria-dumbravita.ro/','https://primaria-dumbravita.ro/feed/','https://giroc.ro/','https://www.primariagiroc.ro/','https://www.mosnita.ro/','https://www.primarialugoj.ro/',
'https://oportunitati-ue.gov.ro/feed/','https://oportunitati-ue.gov.ro/apeluri/','https://oportunitati-ue.gov.ro/wp-json/wp/v2/posts?per_page=10&_fields=id,date,link,title',
'https://www.anpcdefp.ro/','https://tineret.gov.ro/','https://mts.ro/','https://www.dri.gov.ro/','https://dprp.gov.ro/','https://www.icr.ro/','https://www.eeagrants.ro/','https://fdsc.ro/feed/','https://www.finantare.ro/feed','https://grantpress.ro/feed/','https://www.stiriong.ro/feed','https://fonduri-cultura.ro/']
for u in T:
    t0=time.time()
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA,'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,application/json;q=0.9,*/*;q=0.8','Accept-Language':'ro-RO,ro;q=0.9,en;q=0.5'}),timeout=25)
        b=r.read(); h=b[:200000].decode('utf-8','replace'); t=re.search(r'<title[^>]*>([\s\S]{0,90}?)</title>',h)
        print('OK  %s %7d %4.1fs %-95s | %s | %s'%(r.status,len(b),time.time()-t0,u[:95],r.geturl()[:70] if r.geturl()!=u else '',(re.sub(r'\s+',' ',t.group(1)) if t else re.sub(r'\s+',' ',h[:70]))))
    except Exception as e:
        print('NU  %-95s | %s: %s (%.1fs)'%(u[:95],type(e).__name__,str(e)[:110],time.time()-t0))
# registrul national al apelurilor (public, fara cont)
try:
    cj=http.cookiejar.CookieJar(); o=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj)); o.addheaders=[('User-Agent',UA),('Accept','application/json, text/plain, */*'),('Referer','https://fonduri-cultura.ro/')]
    for g in ('https://fonduri-cultura.ro/','https://fonduri-cultura.ro/api/dashboard/call4projects'):
        try: r=o.open(g,timeout=30); print('SDFC GET',g,r.status,len(r.read()))
        except Exception as e: print('SDFC GET',g,type(e).__name__,str(e)[:100])
    print('cookies',[c.name for c in cj])
    x=next((c.value for c in cj if c.name.upper()=='XSRF-TOKEN'),'')
    q=urllib.request.Request('https://fonduri-cultura.ro/api/public-registry/call4projects-base?size=200&page=0&sort=code,desc',data=b'{}',headers={'Content-Type':'application/json','X-XSRF-TOKEN':x},method='POST')
    r=o.open(q,timeout=40); j=json.loads(r.read().decode()); c=j.get('content') or j
    print('SDFC POST',r.status,'apeluri',len(c)); print(json.dumps(c[0],ensure_ascii=False)[:600])
except Exception as e: print('SDFC',type(e).__name__,str(e)[:200])
