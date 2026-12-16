from pathlib import Path
import re, json, csv, hashlib, collections
import pymupdf as pdf
P=Path(__file__).parent; Q=P/'Quellen'; D=P/'Daten'
src=P/'extrahieren.py'
s=src.read_text(encoding='utf-8')
s=s.replace("encoding='utf-8',errors='replace'", "encoding='latin-1'")
s=s.replace("self.r.append(' '.join(''.join(self.c).split()))","self.r.append('\\n'.join(' '.join(z.split()) for z in ''.join(self.c).splitlines() if z.strip()))")
s=s.replace("if 'Frequenzbereich' in row[1]:","if 'Frequenzbereich' in row[1]:")
s=s.replace("r=ranges(row[1],unit)","r=ranges(row[1].splitlines()[0],unit)")
s=s.replace("item['intervalle']=rr or parent","item['intervalle']=rr or parent")
src.write_text(s,encoding='utf-8')
exec(compile(s,str(src),'exec'))
# Entry 248097: header is on p.333, body on p.334. Verified using original PDF.
assert len(errors)==1 and errors[0][2]['id']=='248097'
p=doc[333]; words=p.get_text('words')
end=min(w[1] for w in words if w[4]=='Frequenzteilplan:')-3
marks=[]
for a in words:
    if a[1]>=end or a[0]>=156:continue
    if a[4] in labels:marks.append((a[1],labels[a[4]]))
    elif a[4].startswith('Frequenznutzungs') and a[4]!='Frequenznutzung:':marks.append((a[1],'bedingungen'))
marks.sort()
item=errors[0][2]
for k,(yy,key) in enumerate(marks):
    yy2=marks[k+1][0]-2 if k+1<len(marks) else end
    item[key]='\n'.join(linewords([a for a in words if a[0]>=156 and yy-2<=a[1]<yy2]))
item['intervalle']=ranges(item['teilbereich'])
item['range_status']='Teilbereich'
assert item['intervalle']==[[466460000,466480000]]
assert '2 W ERP' in item['bedingungen']
rows.append(item)
rows.sort(key=lambda x:(x['seite'],int(re.sub(r'\D','',x['id']))))
assert len(rows)==total==1997
assert len({r['id'] for r in rows})==total
(D/'Extraktionsfehler.json').write_text('[]',encoding='utf-8')
# Frequency allocation endpoints include the unassigned below/above limits separately.
assert all(a['hi']==b['lo'] for a,b in zip(freqv,freqv[1:]))
assert freqv[0]['lo']==8300 and freqv[-1]['hi']==3000000000000
def union(intervals,a,b):
    v=sorted((max(a,x),min(b,y)) for x,y in intervals if y>a and x<b and y>x)
    out=[]
    for l,h in v:
        if not out or l>out[-1][1]:out.append([l,h])
        else:out[-1][1]=max(out[-1][1],h)
    return out
def gap(merged,a,b):
    out=[]; x=a
    for l,h in merged:
        if x<l:out.append([x,l])
        x=max(x,h)
    if x<b:out.append([x,b])
    return out
def classification(r):
    if not r['anwendung'].strip():return 'keine konkrete Nutzung eingetragen'
    if 'passiv' in r['dienst'].lower() or 'radioastronom' in r['dienst'].lower() or 'radioastronom' in r['anwendung'].lower():return 'passiv'
    return 'Nutzung im Plan (nicht Messung)'
def candidates(r):
    # Raw extracted lines are retained. Numeric values are only candidate values, not blanket limits.
    cond=r['bedingungen']
    lines=cond.splitlines()
    power=[]
    for i,line in enumerate(lines):
        if not re.search(r'(?:maximal|höchst|peak|spitzen|strahlungsleistung|sendeleistung)',line,re.I):continue
        if not re.search(r'(?:leistung)',line,re.I):continue
        group=line
        if not re.search(r'\d',line) and i+1<len(lines):group+=' '+lines[i+1]
        for m in re.finditer(r'(?<![\d.,])(\d+(?:[,.]\d+)?)\s*([nµμmkM]?)[ ]*W\s*(?:\([^)]{1,40}\)\s*)?(EIRP|ERP|PEP)\b(?!\s*/)',group):
            v=float(m[1].replace(',','.'))*{'':1,'n':1e-9,'µ':1e-6,'μ':1e-6,'m':1e-3,'k':1e3,'M':1e6}[m[2]]
            if v>0:power.append(dict(w=v,typ=m[3],text=group))
    r['leistung_kandidaten']=power
    r['kanalbandbreite']=' | '.join(l for l in lines if re.search(r'Kanalbandbreite|Kanalbreite',l,re.I))
    r['kanalraster']=' | '.join(l for l in lines if re.search(r'Kanalraster|Kanalabstand',l,re.I))
    r['duty_cycle']=' | '.join(l for l in lines if re.search(r'Duty.?Cycle|Tastgrad|Tastverhältnis|Arbeitszyklus|Sendezeitanteil',l,re.I))
    r['modulation']=' | '.join(l for l in lines if re.search(r'Modulation|Modulationsart|Modulationsverfahren',l,re.I))
    r['duplex']=' | '.join(l for l in lines if re.search(r'Duplexfrequenzbereich',l,re.I))
for r in rows:
    r['status']=classification(r);candidates(r)
    r['quelle']='Quellen/Frequenzplan.pdf#page='+str(r['seite'])
    if r['id']=='248097':r['quelle']='Quellen/Frequenzplan.pdf#page=334'
    # 'oberhalb' is outside the chart domain, never considered a point assignment.
    if r['bereich'].startswith('oberhalb'):r['intervalle']=[]
for r in freqv:
    r['schutz']='D340' if re.search(r'\bD340\b',r['bereich']+' '+r['dienst']) else ''
    r['funkdienste']=[dict(text=l,prioritaet='primär' if l.split(' (')[0].split(' D')[0].isupper() else 'sekundär oder gemischt; Original prüfen') for l in r['dienst'].splitlines()]
    r['quelle']='Quellen/FreqV.html'
save('FreqV_original',freqv);save('Frequenzplan_original',rows)
a,b=10000,6000000000
alloc=union([(r['lo'],r['hi']) for r in freqv],a,b)
use=union([z for r in rows if r['status']=='Nutzung im Plan (nicht Messung)' for z in r['intervalle']],a,b)
passive=union([z for r in rows if r['status']=='passiv' for z in r['intervalle']],a,b)
schutz=union([(r['lo'],r['hi']) for r in freqv if r['schutz']],a,b)
g=gap(use,a,b)
save('Nutzungsplan_Luecken',[dict(lo=x,hi=y,bandbreite_hz=y-x,hinweis='Keine hier extrahierte benannte nichtpassive Plannutzung; nicht gleich unbelegt') for x,y in g])
stats=dict(freqv=len(freqv),plan=len(rows),freqv_target=sum(r['hi']>a and r['lo']<b for r in freqv),plan_target=sum(any(y>=a and x<=b for x,y in r['intervalle']) for r in rows),allocation_hz=sum(y-x for x,y in alloc),named_nonpassive_hz=sum(y-x for x,y in use),passive_hz=sum(y-x for x,y in passive),schutz_hz=sum(y-x for x,y in schutz),named_nonpassive_gaps=len(g),power_entries=sum(bool(r['leistung_kandidaten']) for r in rows),bandwidth_entries=sum(bool(r['kanalbandbreite']) for r in rows),raster_entries=sum(bool(r['kanalraster']) for r in rows),duty_entries=sum(bool(r['duty_cycle']) for r in rows),mod_entries=sum(bool(r['modulation']) for r in rows),blank_application=sum(not r['anwendung'] for r in rows))
# Compare original parent ranges to each actual subrange, and record mismatches for review.
mismatch=[]
for r in rows:
    p=ranges(r['bereich'])
    if p and not all(any(u<=x<=y<=v for u,v in p) for x,y in r['intervalle']):
        mismatch.append(dict(id=r['id'],seite=r['seite'],bereich=r['bereich'],teilbereich=r['teilbereich']))
stats['parent_range_mismatches']=len(mismatch)
(D/'Bereichsabweichungen.json').write_text(json.dumps(mismatch,ensure_ascii=False,indent=2),encoding='utf-8')
(D/'Statistik.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf-8')
print('QA',json.dumps(stats,ensure_ascii=False),flush=True)
print('Mismatches',json.dumps(mismatch[:12],ensure_ascii=False),flush=True)
print('Top gaps',sorted(g,key=lambda z:z[1]-z[0],reverse=True)[:12],flush=True)
