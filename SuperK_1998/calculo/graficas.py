"""Regenera los gráficos de la charla a partir de los insumos y CSV incluidos."""
import csv
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter

DIR = Path(__file__).resolve().parent
ROOT = DIR.parents[1]
sys.path.insert(0, str(ROOT))
import mc_atmosferico as mc

FIG = DIR.parent / "figuras"
RESULT = ROOT / "results" / "atmosfericos"
navy, teal, orange, gray, line = "#142D40", "#007F83", "#B25518", "#526979", "#DDE5E9"
plt.rcParams.update({"font.family":"DejaVu Sans", "mathtext.fontset":"dejavusans",
    "font.size":12, "text.color":navy, "axes.labelcolor":navy,
    "axes.edgecolor":gray, "xtick.color":navy, "ytick.color":navy,
    "axes.spines.top":False, "axes.spines.right":False, "axes.axisbelow":True,
    "pdf.fonttype":42, "axes.grid":True, "grid.color":line, "grid.linewidth":0.7})

def save(fig, name):
    fig.savefig(FIG / (name+".pdf"), bbox_inches="tight", pad_inches=.05,
                metadata={"CreationDate":None})
    plt.close(fig)

def rows(file):
    with (RESULT/(file+".csv")).open(encoding="utf8") as stream:
        return list(csv.DictReader(stream))

def oscilacion():
    fig, ax = plt.subplots(figsize=(7.2,3.4))
    x = np.linspace(0, 1700, 1201)
    for a, d, color, style, title in [
        (1,1,teal,"-",r"$\sin^2(2\theta)=1$,  $\Delta m^2=2.2\times10^{-3}\ \mathrm{eV^2}$"),
        (.6,1,orange,"--",r"$\sin^2(2\theta)=0.6$,  misma $\Delta m^2$"),
        (1,2,gray,":",r"$\sin^2(2\theta)=1$,  doble $\Delta m^2$")]:
        ax.plot(x,mc.transicion(x,mc.DM2*d,a),style,color=color,lw=2.5,label=title)
    ax.set(xlim=(0,1700),ylim=(0,1.05),xticks=[0,400,800,1200,1600],
           yticks=[0,.5,1],ylabel=r"$P_{\mu\to\tau}$",xlabel=r"$L/E_\nu$  (km/GeV)")
    ax.legend(loc="lower left",bbox_to_anchor=(-.02,1),frameon=False,fontsize=11.5,
              labelspacing=.26,borderpad=.12)
    save(fig,"transicion")

def flujo():
    f=mc.leer_flujo()
    fig,ax=plt.subplots(figsize=(6.35,3.78))
    # Se grafica una sola franja, sin ponderación por sección eficaz.
    for i,(color,style,key) in enumerate([
        (teal,"-",r"\nu_\mu"),(teal,"--",r"\bar\nu_\mu"),
        (orange,"-",r"\nu_e"),(orange,"--",r"\bar\nu_e")]):
        ax.loglog(f.energia,f.phi[0,:,i],style,color=color,lw=2.4,label="$"+key+"$")
    ax.set(xlim=(.1,10), xlabel=r"$E_\nu$  (GeV)",ylabel=r"$\Phi$  (m$^{-2}$ s$^{-1}$ sr$^{-1}$ GeV$^{-1}$)")
    ax.set_xticks([.1,.2,.5,1,2,5,10],["0.1","0.2","0.5","1","2","5","10"])
    ax.legend(loc="upper right",frameon=False,ncol=2,columnspacing=.8,handlelength=2.2,
              handletextpad=.4,labelspacing=.25,fontsize=13)
    save(fig,"honda")

def comparar():
    a,b=rows("igual_R")
    assert np.isclose(float(a["R"]),float(b["R"]))
    fig,(l,r)=plt.subplots(1,2,figsize=(12.1,2.84),gridspec_kw={"width_ratios":[1.23,1]})
    for ax in [l,r]:
        for s in ax.spines.values():s.set_visible(False)
        ax.yaxis.grid(False)
        ax.axvline(0,color=navy,lw=1.1)
        ax.set(ylim=(-.75,2.75))
        ax.tick_params(length=0,pad=4)
    l.set_yticks([2,0],[r"$\mu\leftrightarrow\tau$"+"\n"+r"$s=1$",r"$\mu\leftrightarrow e$"+"\n"+r"$s=0.7597$"],fontsize=14)
    r.set_yticks([2,0],[r"$\mu\leftrightarrow\tau$",r"$\mu\leftrightarrow e$"],fontsize=14)
    for i,item in enumerate([a,b]):
        y=2*(1-i)
        for j,key,col,label in [(0,'mu',teal,r'$\mu$'),(1,'e',orange,r'$e$')]:
            pos=y+.35-j*.7
            for ax,value,fmt,offset in [
                    (l,100*(float(item['Q_'+key])-1),"+.0f",1.2),
                    (r,float(item['A_'+key]),"+.4f",.012)]:
                ax.barh(pos,value,height=.48,color=col)
                if value == 0:
                    ax.plot(0,pos,'o',color=col,ms=6)
                txt=('0' if value==0 else format(value,fmt)).replace('-','−')
                txt=label+'  '+txt+('%' if ax is l else '')
                ax.text(value+(offset if value>=0 else -offset),pos,txt,fontsize=13.5,
                     ha='left' if value>=0 else 'right',va='center',color=col,fontweight='bold')
    l.set(xlim=(-54,47),xticks=[-30,-15,0,15,30])
    l.xaxis.set_major_formatter(FuncFormatter(lambda x,_:f"{x:.0f}%"))
    r.set(xlim=(-.57,.51),xticks=[-.3,-.15,0,.15,.3])
    r.xaxis.set_major_formatter(FuncFormatter(lambda x,_:f"{x:g}"))
    fig.subplots_adjust(wspace=.25)
    save(fig,"comparacion")

def convergencia():
    fig,ax=plt.subplots(figsize=(5.25,3.2))
    for key,c,marker,tag in [('R',teal,'o',r'$R_{\rm sim}$'),('A_mu',orange,'s',r'$A_\mu$')]:
        r=[w for w in rows('convergencia') if w['observable']==key]
        n=np.array([float(w["N"]) for w in r])
        err=np.array([float(w["se_medio"]) for w in r])
        ax.loglog(n,err,marker+'-',ms=7,color=c,lw=2,label=tag)
    ax.loglog(n,.024*np.sqrt(n[0]/n),'--',color=gray,lw=2,label=r'$\propto N^{-1/2}$')
    ax.set(xlim=(7.5e3,1.3e6),ylim=(.00085,.055),xlabel="Sorteos por réplica",ylabel="Error estándar medio")
    ax.yaxis.set_major_locator(FixedLocator([.001,.003,.01,.03]))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda x,_:f"{x:g}"))
    ax.legend(loc="lower left",bbox_to_anchor=(-.035,1),ncol=3,frameon=False,
              columnspacing=1,handlelength=1.9,handletextpad=.4,fontsize=12,borderpad=0)
    save(fig,"error_mc")

def agua():
    fig,ax=plt.subplots(figsize=(6.65,4))
    for i,(color,txt) in enumerate([(teal,r"\nu_\mu"),(orange,r"\bar\nu_\mu")]):
        for model,ls in [("RFG_LS","--"),("LFG_NAV","-")]:
            e,s=mc.secciones(model)
            ax.semilogx(e,s[i]/e,ls,lw=2.3,color=color,
                        label='$'+txt+'$  '+model.replace('_','-'))
    ax.set(xlim=(.1,10),ylim=(0,None), xlabel=r"$E_\nu$  (GeV)",
           ylabel=r"$\sigma_{\mathrm{agua}}/E_\nu$  ($10^{-38}$ cm$^2$/GeV)")
    ax.set_xticks([.1,.2,.5,1,2,5,10],["0.1","0.2","0.5","1","2","5","10"])
    ax.legend(loc="lower left",bbox_to_anchor=(-.04,1),frameon=False,ncol=2,fontsize=11)
    save(fig,"agua")
if __name__ == '__main__':
    for plot in [oscilacion, flujo, comparar, convergencia, agua]:
        plot()
