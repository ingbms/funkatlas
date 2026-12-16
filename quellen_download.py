from pathlib import Path
import requests, re, json, hashlib, concurrent.futures
from html.parser import HTMLParser
from urllib.parse import urljoin,urlparse
P=Path(__file__).parent/'Quellen'
P.mkdir(exist_ok=True)
class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.href=None;self.buf=[]
    def handle_starttag(self,t,a):
        if t=='a':self.href=dict(a).get('href');self.buf=[]
    def handle_data(self,d):
        if self.href:self.buf.append(d)
    def handle_endtag(self,t):
        if t=='a' and self.href:self.links.append((self.href,' '.join(''.join(self.buf).split())));self.href=None
idx='https://www.bundesnetzagentur.de/DE/Fachthemen/Telekommunikation/Frequenzen/Allgemeinzuteilungen/start.html'
extra={'FreqV':'https://www.gesetze-im-internet.de/freqv/anlage.html','AFuV':'https://www.gesetze-im-internet.de/afuv_2005/anlage_1.html','EMF':'https://www.bundesnetzagentur.de/DE/Fachthemen/Telekommunikation/Technik/EMF/start.html','Verwaltungsvorschriften':'https://www.bundesnetzagentur.de/DE/Fachthemen/Telekommunikation/Frequenzen/Grundlagen/Verwaltungsvorschriften/start.html','Allgemeinzuteilungen':idx}
manifest=[]
def get(name,url,expect_pdf=False):
    target=P/name
    try:
        r=requests.get(url,timeout=(12,45),headers={'User-Agent':'Mozilla/5.0'});r.raise_for_status()
        if expect_pdf and not r.content.startswith(b'%PDF'):raise ValueError('Not PDF')
        target.write_bytes(r.content)
        return dict(file=name,url=r.url,bytes=len(r.content),sha256=hashlib.sha256(r.content).hexdigest(),status='OK')
    except Exception as e:return dict(file=name,url=url,status=str(e))
for k,u in extra.items():
    if k=='FreqV' and (P/'FreqV.html').exists():continue
    manifest.append(get(k+'.html',u))
links=Links();links.feed((P/'Allgemeinzuteilungen.html').read_text(encoding='utf-8',errors='replace'))
jobs={}
for href,title in links.links:
    if '.pdf' not in href.lower():continue
    u=urljoin(idx,href); name=Path(urlparse(u).path).name
    if not name.lower().endswith('.pdf'):continue
    jobs[u]=(name,u,title)
print('general allocation PDF links',len(jobs),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    fs={pool.submit(get,'AZ_'+name,u,True):title for name,u,title in jobs.values()}
    for f in concurrent.futures.as_completed(fs):
        row=f.result();row['title']=fs[f];manifest.append(row)
        print(row['file'],row['status'],flush=True)
for name,url in [('Frequenzplan.pdf','https://data.bundesnetzagentur.de/Bundesnetzagentur/SharedDocs/Downloads/DE/Sachgebiete/Telekommunikation/Unternehmen_Institutionen/Frequenzen/202608_Frequenzplan.pdf'),('FreqV.html',extra['FreqV'])]:
    b=(P/name).read_bytes();manifest.append(dict(file=name,url=url,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),status='OK'))
(P/'Manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print('OK',sum(r['status']=='OK' for r in manifest),'of',len(manifest),flush=True)
