"""Análisis pareado del corte de la tesis. Ejecutar desde la raíz."""
from pathlib import Path
import re
import numpy as np
import pandas as pd
from scipy.stats import binomtest, rankdata, shapiro
from collections import Counter
R=Path('datos/crudos')
E=Path('evidencias')
P=Path('datos/procesados')
P.mkdir(exist_ok=True,parents=True)
h=pd.read_csv(R/'hallazgos.csv',dtype={'Version':str})
a=pd.read_csv(R/'Cotejo_CVE_fase2.csv',dtype={'Versión':str})
m=pd.read_csv(R/'resultados_por_modelo.csv')
env=pd.read_csv(R/'resultados_por_entorno.csv')
assert m.ID_Modelo.nunique()==len(m)==80 and len(env)==env.Entorno_ID.nunique()==41
assert set(m.Entorno_ID)==set(env.Entorno_ID)
h['fila_fuente']=np.arange(len(h))+2
def normalizar(r):
    name,ver=r.Componente,r.Version
    if pd.isna(ver) and ':' in name: name,ver=name.rsplit(':',1)
    return re.sub(r'[-_.]+','-',name.lower()),ver
h[['paquete','version']]=h.apply(lambda r:pd.Series(normalizar(r)),axis=1)
h['id_cve']=h.ID.str.fullmatch(r'CVE-\d{4}-\d{4,}',na=False)
h['sin_puntaje']=h.CVSS_comun.isna()
h['elegible']=h.id_cve & h.CVSS_comun.ge(7)
h['repetida']=h.duplicated(['Entorno_ID','Herramienta','ID','paquete','version'],keep=False)
h=h.merge(a[['CVE','Paquete','Versión','GitHub PyPI']],how='left',left_on=['ID','paquete','version'],right_on=['CVE','Paquete','Versión'],validate='many_to_one')
assert h.loc[h.elegible,'GitHub PyPI'].notna().all()
for path in [E/'B5_datos_procesados.csv',P/'hallazgos_tidy.csv']:h.to_csv(path,index=False)
pd.DataFrame([(k,int(h[k].sum())) for k in ['id_cve','sin_puntaje','elegible','repetida']]+[('filas conservadas',len(h))],columns=['marca','cantidad']).to_csv(E/'B5_bitacora.csv',index=False)
def resumir(etiqueta,sub):
    rows=[]
    for en in env.Entorno_ID:
        t=sub[sub.Entorno_ID==en];g=set(t[t.Herramienta=='Grype'].ID);d=set(t[t.Herramienta=='DC'].ID);u=len(g|d)
        rows.append((en,len(g),len(d),u,len(g)/u if u else np.nan,len(d)/u if u else np.nan))
    b=pd.DataFrame(rows,columns=['entorno','G','DC','union','cob_g','cob_dc'])
    if etiqueta=='principal':
        assert np.array_equal(b[['G','DC','union']].values,env[['CVE_Grype','CVE_DC','Union']].values)
    b['delta']=b.cob_g-b.cob_dc
    b.to_csv(P/(etiqueta+'.csv'),index=False)
    x=b.delta.dropna().to_numpy(); rng=np.random.default_rng(233)
    lo,hi=np.quantile(rng.choice(x,(20000,len(x)),replace=True).mean(axis=1),[.025,.975])
    n=(b['union']>0).sum();p=binomtest(n,len(b),.5,alternative='greater').pvalue
    ci=binomtest(n,len(b)).proportion_ci(.95)
    signos=x[x!=0];ps=binomtest(int((signos>0).sum()),len(signos)).pvalue
    rangos=rankdata(np.abs(signos)); positivos=rangos[signos>0].sum(); negativos=rangos[signos<0].sum()
    conteos=Counter({0:1})
    for peso in (2*rangos).astype(int):
        conteos.update({total+peso:veces for total,veces in list(conteos.items())})
    w=min(positivos,negativos)
    pw=min(1.,2*sum(v for total,v in conteos.items() if total<=round(2*w))/2**len(signos))
    gsolo=int(((b.G>0)&(b.DC==0)).sum()); dsolo=int(((b.DC>0)&(b.G==0)).sum())
    pm=binomtest(gsolo,gsolo+dsolo).pvalue if gsolo+dsolo else 1.
    return dict(Wilcoxon_W=w,p_Wilcoxon=pw,biserial=(positivos-negativos)/(positivos+negativos),p_Shapiro=shapiro(x).pvalue,solo_G=gsolo,solo_DC=dsolo,p_McNemar=pm,escenario=etiqueta,entornos=len(b),positivos=n,cve=sub.ID.nunique(),IC_prop_inf=ci.low,IC_prop_sup=ci.high,p_binomial=p,cobertura_G=b.cob_g.mean(),cobertura_DC=b.cob_dc.mean(),diferencia_media=x.mean(),IC_delta_inf=lo,IC_delta_sup=hi,pares_sin_empate=len(signos),p_signos=ps)
base=h[h.elegible]
res=[resumir('principal',base),resumir('rango_PyPI',base[base['GitHub PyPI']=='Dentro'])]
pd.DataFrame(res[:1]).to_csv(E/'B5_resultados.csv',index=False)
pd.DataFrame(res).to_csv(E/'B5_sensibilidad.csv',index=False)
