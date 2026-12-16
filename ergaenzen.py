from pathlib import Path
import json,re,csv,hashlib,collections
import pymupdf as pdf
P=Path(__file__).parent; Q=P/'Quellen'; D=P/'Daten'
def load(n):return json.loads((D/(n+'.json')).read_text(encoding='utf-8'))
def save(n,rows):
    (D/(n+'.json')).write_text(json.dumps(rows,ensure_ascii=False),encoding='utf-8')
    if rows and isinstance(rows,list) and isinstance(rows[0],dict):
        with (D/(n+'.csv')).open('w',newline='',encoding='utf-8-sig') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter=';');w.writeheader();w.writerows(rows)
r=load('Frequenzplan_original')
for x in r:
    if x['id']=='488005':x['intervalle']=[[171110000000,171450000000]]
    if x['id']=='3004':x['status']='Nutzung im Plan (nicht Messung)';x['range_status']='Rahmenbereich für Einzelfrequenzen; keine durchgehende Kanalnutzung'
save('Frequenzplan_original',r)
audit=load('Bereichsabweichungen')
for x in audit:x['pruefung']='Original bestätigt; Einzelfrequenzen innerhalb größerem Rahmen' if x['id']=='3004' else 'Original enthält Dezimalpunkt; normalisiert auf 171,11 GHz'
save('Bereichsabweichungen',audit)
manifest=json.loads((Q/'Manifest.json').read_text(encoding='utf-8'))
titles={x['file']:x.get('title','') for x in manifest}
pages=[]; tables=[]; srds=[]; failed=[]
def extract_cells(page,t):
    # Word positions instead of table.extract() avoid concatenating neighboring words.
    words=page.get_text('words')
    out=[]
    for row in t.rows:
        rr=[]
        for box in row.cells:
            if box is None:rr.append('');continue
            x0,y0,x1,y1=box
            ww=[w for w in words if x0<=((w[0]+w[2])/2)<x1 and y0<=((w[1]+w[3])/2)<y1]
            lines=[]
            for w in sorted(ww,key=lambda a:((a[1]+a[3])/2,a[0])):
                yy=(w[1]+w[3])/2
                if not lines or abs(yy-lines[-1][0])>3:lines.append([yy,[w]])
                else:lines[-1][1].append(w)
            rr.append('\n'.join(' '.join(w[4] for w in sorted(ws,key=lambda w:w[0])) for _,ws in lines))
        out.append(rr)
    return out
def norm_range(s):
    s=re.sub(r'\s*,\s*',',',s).replace('–','-').replace('−','-')
    n=r'\d+(?:[ \u00a0]\d{3})*(?:[,.]\d+)?'
    out=[]
    for m in re.finditer(r'('+n+r')\s*(kHz|MHz|GHz|Hz)?\s*-\s*('+n+r')\s*(kHz|MHz|GHz|Hz)',s,re.I):
        a,u,b,v=m.groups();u=u or v
        cv=lambda x,unit:round(float(x.replace(' ','').replace('\u00a0','').replace(',','.'))*{'hz':1,'khz':1e3,'mhz':1e6,'ghz':1e9}[unit.lower()])
        lo,hi=cv(a,u),cv(b,v)
        if lo<=hi:out.append([lo,hi])
    if not out:
        m=re.fullmatch(r'\s*('+n+r')\s*(kHz|MHz|GHz|Hz)\s*',s,re.I)
        if m:
            x=round(float(m[1].replace(' ','').replace(',','.'))*{'hz':1,'khz':1e3,'mhz':1e6,'ghz':1e9}[m[2].lower()]);out=[[x,x]]
    return out
for file in sorted(Q.glob('AZ_*.pdf')):
    doc=pdf.open(file)
    for i,p in enumerate(doc):
        pages.append(dict(file=file.name,title=titles.get(file.name,''),seite=i+1,text=p.get_text(sort=True)))
        if file.name!='AZ_vfg91_2025.pdf':continue
        if not 7<=i<=29:continue
        try:
            for t in p.find_tables().tables:
                rows=extract_cells(p,t)
                if t.col_count!=6:continue
                for a in rows[1:]:
                    if not a[0].strip() or 'Frequenzband' in a[1]:continue
                    ints=norm_range(a[1].replace('\n',' '))
                    srds.append(dict(id=a[0],seite=i+1,bereich=a[1],anwendung=a[2],grenze=a[3],bedingungen=a[4],beschraenkungen=a[5],intervalle=ints,quelle='Quellen/'+file.name+'#page='+str(i+1)))
        except Exception as e:failed.append([file.name,i+1,str(e)])
save('Allgemeinzuteilungen_Seiten',pages)
save('SRD_Tabelle',srds)
save('SRD_Tabellenfehler',failed)
print('general pages',len(pages),'SRD rows',len(srds),'with parsed range',sum(bool(x['intervalle']) for x in srds),'errors',failed,flush=True)
print('SRD example',[(x['id'],x['bereich'],x['grenze'],x['intervalle']) for x in srds if x['id'] in ['48','54']][:6],flush=True)
print('unparsed SRD',[(x['id'],x['bereich']) for x in srds if not x['intervalle']][:30],flush=True)
