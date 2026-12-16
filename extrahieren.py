from pathlib import Path
import pymupdf as pdf, re, csv, json, collections, hashlib, html
from html.parser import HTMLParser
P=Path(__file__).parent
Q=P/'Quellen'
D=P/'Daten'; D.mkdir(exist_ok=True)
class Tables(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.tables=[]; self.t=None; self.r=None; self.c=None
    def handle_starttag(self,tag,attrs):
        if tag=='table': self.t=[]
        if tag=='tr' and self.t is not None: self.r=[]
        if tag in ('td','th') and self.r is not None: self.c=[]
        if tag in ('br','p','div') and self.c is not None: self.c.append('\n')
    def handle_data(self,d):
        if self.c is not None: self.c.append(d)
    def handle_endtag(self,tag):
        if tag in ('td','th') and self.c is not None: self.r.append('\n'.join(' '.join(z.split()) for z in ''.join(self.c).splitlines() if z.strip())); self.c=None
        if tag=='tr' and self.r is not None: self.t.append(self.r); self.r=None
        if tag=='table' and self.t is not None: self.tables.append(self.t); self.t=None
def save(name,rows):
    if not rows:return
    with (D/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter=';'); w.writeheader(); w.writerows(rows)
    (D/(name+'.json')).write_text(json.dumps(rows,ensure_ascii=False),encoding='utf-8')
def val(s): return float(re.sub(r'[\s.]','',s).replace(',','.'))
def ranges(s,default=None):
    s=s.replace('\u00ad','').replace('−','-').replace('–','-').replace('—','-')
    n=r'\d+(?:[ \u00a0\u202f]\d{3})*(?:,\d+)?'
    out=[]
    for m in re.finditer(r'('+n+r')\s*(kHz|MHz|GHz|Hz)?\s*-\s*('+n+r')\s*(kHz|MHz|GHz|Hz)?',s,re.I):
        a,u,b,v=m.groups(); u=u or v or default; v=v or u or default
        if not u or not v: continue
        fac={'hz':1,'khz':1000,'mhz':1e6,'ghz':1e9}
        lo=val(a)*fac[u.lower()]; hi=val(b)*fac[v.lower()]
        if hi>=lo:out.append([round(lo),round(hi)])
    if not out:
        for m in re.finditer(r'('+n+r')\s*(kHz|MHz|GHz|Hz)',s,re.I):
            x=round(val(m[1])*{'hz':1,'khz':1e3,'mhz':1e6,'ghz':1e9}[m[2].lower()]); out.append([x,x])
    return out
t=Tables(); t.feed((Q/'FreqV.html').read_text(encoding='latin-1'))
print('HTML tables',[(len(x),x[0][:4] if x else []) for x in t.tables][:12],flush=True)
freqv=[]
for table in t.tables:
    unit=None
    for row in table:
        if len(row)>=4 and not re.fullmatch(r'\d+[a-zA-Z]?',row[0].strip()):
            if 'Frequenzbereich' in row[1]:
                u=re.search(r'\b(kHz|MHz|GHz)\b',row[1])
                if u:unit=u[1]
        if len(row)<4 or not re.fullmatch(r'\d+[a-zA-Z]?',row[0].strip()):continue
        r=ranges(row[1].splitlines()[0],unit)
        if not r: continue
        for lo,hi in r:
            freqv.append(dict(id=row[0],lo=lo,hi=hi,bereich=row[1],dienst=row[2],nutzung=row[3],source='FreqV.html'))
print('FreqV parsed',len(freqv),freqv[:3],flush=True)
save('FreqV_original',freqv)
doc=pdf.open(Q/'Frequenzplan.pdf')
labels={'Frequenzbereich:':'bereich','Nutzungsbestimmung(en):':'bestimmungen','Funkdienst:':'dienst','Nutzung:':'nutzung','Frequenznutzung:':'anwendung','Frequenzteilbereich(e):':'teilbereich'}
rows=[]; errors=[]; total=0
def linewords(words):
    lines=[]
    for w in sorted(words,key=lambda a:((a[1]+a[3])/2,a[0])):
        y=(w[1]+w[3])/2
        if not lines or abs(y-lines[-1][0])>3:lines.append([y,[w]])
        else:lines[-1][1].append(w)
    return [' '.join(a[4] for a in sorted(ws,key=lambda a:a[0])) for _,ws in lines]
for i,p in enumerate(doc):
    words=p.get_text('words')
    starts=sorted([w for w in words if w[4]=='Frequenzteilplan:' and w[0]<170],key=lambda w:w[1])
    for j,w in enumerate(starts):
        total+=1
        y=w[1]; end=starts[j+1][1]-3 if j+1<len(starts) else p.rect.height-20
        part=[a for a in words if y-3<=a[1]<end]
        cut=w[2]+3
        header=[a for a in part if abs(a[1]-y)<4]
        txt=' '.join(linewords(header))
        m=re.search(r'Frequenzteilplan:\s*(\S+)\s+Eintrag:\s*(\S+)\s+Stand:\s*(.*)',txt)
        if not m: errors.append([i+1,'header',txt]); continue
        marks=[]
        for a in part:
            if a[0]>=cut:continue
            if a[4] in labels: marks.append((a[1],labels[a[4]]))
            elif a[4].startswith('Frequenznutzungs') and a[4] != 'Frequenznutzung:':marks.append((a[1],'bedingungen'))
        marks.sort()
        item=dict(id=m[2],teilplan=m[1],stand=m[3],seite=i+1,bereich='',bestimmungen='',dienst='',nutzung='',anwendung='',teilbereich='',bedingungen='')
        for k,(yy,key) in enumerate(marks):
            yy2=marks[k+1][0]-2 if k+1<len(marks) else end
            field=[a for a in part if a[0]>=cut and yy-2<=a[1]<yy2]
            item[key]='\n'.join(linewords(field))
        rr=ranges(item['teilbereich'])
        parent=ranges(item['bereich'])
        if not rr and not parent: errors.append([i+1,'range',item]); continue
        item['range_status']='Teilbereich' if rr else 'nur Rahmenbereich; keine konkrete Nutzung'
        item['intervalle']=rr or parent
        rows.append(item)
print('PDF page count',len(doc),'headers',total,'parsed',len(rows),'errors',len(errors),'unique ids',len({r['id'] for r in rows}),flush=True)
print('sample',json.dumps(rows[:2],ensure_ascii=False),flush=True)
print('errors sample',json.dumps(errors[:10],ensure_ascii=False)[:4000],flush=True)
(D/'Extraktionsfehler.json').write_text(json.dumps(errors,ensure_ascii=False,indent=2),encoding='utf-8')
save('Frequenzplan_original',rows)
(D/'PDF_Seiten.json').write_text(json.dumps([p.get_text(sort=True) for p in doc],ensure_ascii=False),encoding='utf-8')
print('files',[(p.name,p.stat().st_size) for p in D.iterdir()],flush=True)
