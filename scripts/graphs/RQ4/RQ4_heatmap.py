"""Run python RQ4_heatmap.py after installing matplotlib.
Optional: python RQ4_heatmap.py my_pivot.csv
CSV: one header row, then eight rows with barrier, small, medium, large
and optionally the published EU-27 10+ rate as a fifth column.
Use percentage points (70.87, not 0.7087). Omit totals.
"""
import csv
from pathlib import Path
import sys
import textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

i=2
# Kanaries export values in displayed order, with labels from ChartLoad.
rows = [
    ['Lack of relevant expertise',70.87,69.18,65.11],
    ['Lack of clarity about the legal consequences',54.79,49.41,51.22],
    ['Concerns regarding violation of data protection and privacy',52.49,52.32,58.76],
    ['Difficulties with availability or quality of the necessary data',43.66,42.83,43.81],
    ['Incompatibility with existing equipment/software or systems',41.69,41.98,37.99],
    ['The costs seem too high',38.82,37.32,34.78],
    ['Ethical considerations',25.31,22.70,21.20],
    ['AI technologies are not useful for the enterprise',19.22,13.76,9.77],
]
if len(sys.argv)>1:
    with Path(sys.argv[1]).open(encoding='utf-8-sig',newline='') as f:
        delimiter=csv.Sniffer().sniff(f.readline(),delimiters=',;\t').delimiter
        rows=[[r[0].strip(),*[float(s.strip().rstrip('%').replace(',','.')) for s in r[1:]]]
              for r in csv.reader(f,delimiter=delimiter) if r]
if (len(rows)!=8 or len({r[0] for r in rows})!=8 or
    len({len(r) for r in rows})!=1 or len(rows[0]) not in (4,5) or
    any(not r[0] or any(not 0<=v<=100 for v in r[1:]) for r in rows)):
    raise ValueError('Check eight distinct barriers and percentage columns.')
if len(rows[0])==5:
    rows.sort(key=lambda r:r[4],reverse=True)
else:
    print('Preserving supplied row order. Check against published 10+ rates.')
data=np.array([r[1:4] for r in rows])
maximum=data.max()
if maximum<=1:
    raise ValueError('Check percentage scale.')
fig=plt.figure(figsize=(12,9.6))
ink='#142c40'
def label(x,y,s,size=12,bold=False,color=ink,align='left'):
    fig.text(x,y,s,fontsize=size,weight='bold' if bold else 'normal',
             color=color,ha=align,va='center',linespacing=1.2)
label(.04,.956,'Reported barriers to AI adoption in the EU-27, 2025',23,True)
label(.04,.894,'Each cell shows the share of enterprises in that size class that reported the barrier.\nThe base is enterprises that had ever considered using AI.',13)
left=.46
width=.50
top=.782
height=.58
label(.04,.81,'Reported barrier',13,True)
for j,name in enumerate(['Small\n10–49','Medium\n50–249','Large\n250+']):
    label(left+(j+.5)*width/3,.817,name,12,True,align='center')
ax=fig.add_axes([left,top-height,width,height])
im=ax.imshow(data,cmap='Blues',vmin=0,vmax=maximum,aspect='auto',interpolation='nearest')
ax.set_axis_off()
for k in range(1,8):
    ax.axhline(k-.5,color='white',lw=2)
for k in (1,2):
    ax.axvline(k-.5,color='white',lw=2)
for i,row in enumerate(rows):
    y=top-(i+.5)*height/8
    label(.04,y,textwrap.fill(row[0],42),12)
    if i: fig.add_artist(plt.Line2D([.04,left-.01],[y+height/16]*2,transform=fig.transFigure,color='#dbe4ee',lw=.8))
    for j,value in enumerate(data[i]):
        rgb=np.array(im.cmap(im.norm(value))[:3])
        linear=np.where(rgb<=.02045,rgb/12.92,((rgb+.055)/1.055)**2.4)
        luminance=linear@[.2126,.7152,.0722]
        ax.text(j,i,f'{value:.2f}%',ha='center',va='center',fontsize=14,
                weight='bold',color='black' if luminance>.179 else 'white')
label(.04,.164,'Share reporting each barrier',12,True)
bar=fig.colorbar(im,cax=fig.add_axes([left,.161,width,.014]),orientation='horizontal')
bar.outline.set_visible(False)
ticks=[0,20,40,60,maximum] if maximum>=70 else np.linspace(0,maximum,4)
bar.set_ticks(ticks,labels=[f'{t:g}%' for t in ticks])
bar.ax.tick_params(length=0,pad=4,labelsize=10,colors=ink)
label(.04,.096,'Size classes refer to persons employed. Enterprises could report multiple barriers, so percentages',11)
label(.04,.072,'need not sum to 100%. Reported reasons alone cannot establish causation.',11)
label(.04,.032,'Source: Eurostat (isoc_eb_ai), 2025   •   Syed Abdullah Hasan   •   Python / Matplotlib',10,color='#475e72')
base=Path(__file__).resolve().parent/('RQ4_local' if len(sys.argv)>1 else f'RQ4_MPL_V1_{i}')
for ext in ['png','pdf']:
    fig.savefig(base.with_suffix('.'+ext),dpi=300,facecolor='white')
plt.close(fig)
print('Saved PNG and PDF:',base)