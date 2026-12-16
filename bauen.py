from pathlib import Path
import json
P=Path(__file__).parent
D=P/'Daten'
def load(n):return json.loads((D/(n+'.json')).read_text(encoding='utf-8'))
raw=dict(alloc=load('FreqV_original'),plan=load('Frequenzplan_original'),srd=[r for r in load('SRD_Tabelle') if r['intervalle'] and r['seite']<29],other=[],planPages=load('PDF_Seiten'),azPages=load('Allgemeinzuteilungen_Seiten'),manifest=json.loads((P/'Quellen'/'Manifest.json').read_text(encoding='utf-8')))
s=(P/'Atlas_V3_Template.html').read_text(encoding='utf-8')
(P/'Funkatlas_DE_V3.html').write_text(s.replace('/*__DATA__*/null',json.dumps(raw,ensure_ascii=False).replace('</','<\\/')),encoding='utf-8')
print('Built', (P/'Funkatlas_DE_V3.html').stat().st_size, 'SRD',len(raw['srd']))
