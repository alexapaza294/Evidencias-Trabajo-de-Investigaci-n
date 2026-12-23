from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
e=Path('evidencias'); b=pd.read_csv('datos/procesados/principal.csv');r=pd.read_csv(e/'B5_sensibilidad.csv')
plt.rcParams.update({'font.size':10,'axes.spines.right':False,'axes.spines.top':False})
fig,ax=plt.subplots(figsize=(7,3.4))
for i,v in r.iterrows():
    m=v.diferencia_media*100
    ax.errorbar(m,i,xerr=[[m-v.IC_delta_inf*100],[v.IC_delta_sup*100-m]],fmt='o',color='#1c626b',capsize=5,label='Media e IC bootstrap pareado del 95 %' if i==0 else None)
ax.set_yticks([0,1],['Principal','Rango PyPI']);ax.set_xlim(0,102);ax.set_ylim(-.55,1.7);ax.legend(loc='upper left');ax.set_xlabel('Cobertura Grype menos Dependency-Check (puntos porcentuales)');ax.set_title('Diferencia de cobertura en 41 entornos');fig.text(.03,.015,'Fuente: B5_sensibilidad.csv · B6_generar_figuras.py',fontsize=8);fig.tight_layout(rect=(0,.06,1,1));fig.savefig(e/'B6_fig1.png',dpi=170);plt.close(fig)
fig,ax=plt.subplots(figsize=(7,3.4));ax.hist(b['union'],bins=[10,20,30,40,50,60],color='#306a85',edgecolor='white',label='41 entornos');ax.legend();ax.set_title('Distribución de los CVE únicos por entorno');ax.set_xlabel('CVE únicos en la unión de herramientas');ax.set_ylabel('Entornos (cantidad)');fig.text(.03,.015,'Fuente: datos/procesados/principal.csv · B6_generar_figuras.py',fontsize=8);fig.tight_layout(rect=(0,.06,1,1));fig.savefig(e/'B6_fig2.png',dpi=170)
