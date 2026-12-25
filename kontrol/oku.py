#!/usr/bin/env python3
"""MEB konu soru dağılım tablosunu okur, kapsam.json ile karşılaştırır.
Kullanım: python3 -I kontrol/oku.py "<Ders>" <dosya.xlsx> [--yaz]
--yaz: kapsam.json'u ve sinav.json'daki senaryo/sen alanlarını yeniler (konu listesini, ids/names, DEĞİŞTİRMEZ)."""
import sys,json,re,hashlib,os,openpyxl
K=os.path.dirname(os.path.abspath(__file__)); D=lambda f:os.path.join(K,f); S=os.path.join(K,'..','sinav.json')
c=lambda x:re.sub(r'\s+',' ',str(x)).strip() if x is not None else ''
def oku(f):
    wb=openpyxl.load_workbook(f,data_only=True); s=next(w for w in wb if w.title.strip().startswith('9')); M={}
    for r in s.merged_cells.ranges:
        for a in range(r.min_row,r.max_row+1):
            for b in range(r.min_col,r.max_col+1): M[a,b]=s.cell(r.min_row,r.min_col).value
    g=lambda a,b:c(M.get((a,b),s.cell(a,b).value)); C=range(1,s.max_column+1)
    h=next(a for a in range(1,s.max_row) for b in C if 'Öğrenme Çıktı' in g(a,b)); o=next(b for b in C if 'Öğrenme Çıktı' in g(h,b))
    T=[b for b in C if '2. Ortak' in g(h,b)]; assert T,'2. yazılı sütunu yok'; L=[b for b in T if g(h+1,b).startswith('Senaryo')] or T; R=[]
    for a in range(h+2,s.max_row+1):
        t=c(s.cell(a,o).value)
        if not t or 'TOPLAM' in t.upper(): continue
        v=[int(float(x)) if re.fullmatch(r'[\d.]+',x) else 0 for x in (c(s.cell(a,b).value) for b in L)]
        if sum(v): R.append({'unite':g(a,1),'konu':g(a,2) if o>2 else '','cikti':t[:160],'s':v})
    return {'dosya':os.path.basename(f),'senaryo':len(L) if R else 0,'ciktilar':R}
def fark(e,y):
    r=[]; E={x['cikti'].strip():x['s'] for x in e.get('ciktilar',[])}
    if e.get('senaryo',0)!=y['senaryo']: r.append(f"senaryo sayısı {e.get('senaryo',0)} -> {y['senaryo']}")
    for x in y['ciktilar']:
        o=E.pop(x['cikti'].strip(),None)
        if o is None: r.append('EKLENDİ '+x['cikti'])
        elif o!=x['s']: r.append(f"soru {o} -> {x['s']} {x['cikti'][:70]}")
    return r+['ÇIKARILDI '+k for k in E]
def sen(ders,y):
    m=json.load(open(D('esleme.json')))['dersler'].get(ders,{}); n=y['senaryo']; out={}; used=set()
    for k,codes in m.items():
        rows=[r for r in y['ciktilar'] if any(q in (r['unite'][:1]+' ' if ders.startswith('Türk') else '')+r['cikti'] for q in codes)]; used|={r['cikti'] for r in rows}
        out[k]=sum(any(r['s'][i] for r in rows) for i in range(n))
    return out,[r['cikti'] for r in y['ciktilar'] if r['cikti'] not in used]
if __name__=='__main__':
    ders,f=sys.argv[1:3]; yaz='--yaz' in sys.argv; k=json.load(open(D('kapsam.json'))); assert ders in k['dersler'],'ders adı'; y=oku(f); r=fark(k['dersler'][ders],y); z,bos=sen(ders,y); h=hashlib.sha256(open(f,'rb').read()).hexdigest()
    print('daha önce işlendi' if h in k.get('islenen',{}).values() else 'yeni dosya'); print('\n'.join(r) or 'FARK YOK'); print('Hiçbir senaryoda kalmayan konular:',[a for a,b in z.items() if b==0]); print('Eşlemesi olmayan çıktılar:',bos)
    if yaz:
        k['dersler'][ders]=y; k.setdefault('islenen',{})[ders]=h; json.dump(k,open(D('kapsam.json'),'w'),ensure_ascii=False,indent=1); j=json.load(open(S)); e=next(x for x in j['exams'] if x['ders']==ders)
        if y['senaryo'] and z: e['senaryo']=y['senaryo']; e['sen']=z
        json.dump(j,open(S,'w'),ensure_ascii=False,indent=1); open(S,'a').write('\n'); print('yazıldı')
