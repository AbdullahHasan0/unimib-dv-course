"""Run python RQ1_plotly.py RQ1.csv on the filtered 2025 Eurostat file.
Requires plotly. Open the HTML online for Plotly's basemap. Use the camera for PNG.
"""
import csv, sys, math
from pathlib import Path
import plotly.graph_objects as go

countries = """AT AUT Austria
BE BEL Belgium
BG BGR Bulgaria
HR HRV Croatia
CY CYP Cyprus
CZ CZE Czechia
DK DNK Denmark
EE EST Estonia
FI FIN Finland
FR FRA France
DE DEU Germany
EL GRC Greece
HU HUN Hungary
IE IRL Ireland
IT ITA Italy
LV LVA Latvia
LT LTU Lithuania
LU LUX Luxembourg
MT MLT Malta
NL NLD Netherlands
PL POL Poland
PT PRT Portugal
RO ROU Romania
SK SVK Slovakia
SI SVN Slovenia
ES ESP Spain
SE SWE Sweden"""
names, lookup = {}, {'gr':'GRC','czech republic':'CZE'}
for row in countries.splitlines():
    short, iso, name = row.split(' ',2)
    names[iso] = name
    for key in (short, iso, name):
        lookup[key.lower()] = iso

path = Path(sys.argv[1])
rates = {}
benchmark = 19.95  # supplied by student, replaced if EU row present
seen_eu = False
with path.open(encoding='utf-8-sig', newline='') as f:
    dialect = csv.Sniffer().sniff(f.readline(), delimiters=',;\t')
    f.seek(0)
    for record in csv.DictReader(f, dialect=dialect):
        r = {k.strip().lower():v.strip() for k,v in record.items()}
        geo = (r.get('geo') or r.get('country','')).lower()
        raw = r.get('obs_value') or r.get('ai adoption rate (%)','')
        value = float(raw.rstrip('%').replace(',','.'))
        if not 0 <= value <= 100 or float(r.get('time_period',2025)) != 2025:
            raise ValueError(record)
        if r.get('obs_flag') or r.get('conf_status'):
            print('Review flags:', record)
        if geo in ('eu27_2020','eu-27','eu27') or geo.startswith('european union - 27'):
            if seen_eu: raise ValueError('Duplicate EU benchmark')
            benchmark, seen_eu = value, True
            continue
        if geo not in lookup: raise ValueError('Unknown country: '+geo)
        iso = lookup[geo]
        if iso in rates: raise ValueError('Duplicate country: '+geo)
        rates[iso] = value
if names.keys() != rates.keys():
    raise ValueError('Missing: '+str(names.keys()-rates.keys()))
lo, hi = min(rates.values()), max(rates.values())
if hi <= lo or hi <= 1: raise ValueError('Check percentage scale (0 to 100)')
print('Check against your source:',lo,hi,benchmark)
edges = [lo+i*(hi-lo)/7 for i in range(8)]
colors = ['#e5f7cf','#b6e4bc','#75c8c4','#49a9c5','#288bbc','#0b69aa','#264b88']
fig = go.Figure()
for i,c in enumerate(colors):
    keys = [k for k,v in rates.items() if edges[i]<=v and (i==6 or v<edges[i+1])]
    label = f'{edges[i]:.2f}–<{edges[i+1]:.2f}%' if i<6 else f'{edges[i]:.2f}–{hi:.2f}%'
    print(label, keys)
    fig.add_choropleth(locations=keys, z=[rates[k] for k in keys],
        text=[names[k] for k in keys], name=label, showlegend=True,
        colorscale=[[0,c],[1,c]], showscale=False, marker_line_width=.6,
        marker_line_color='white',hovertemplate='%{text} %{z:.2f}%<extra></extra>')
# Selective labels, with geographic leader lines to the two verified extrema.
if rates['DNK'] != hi or rates['ROU'] != lo:
    raise ValueError('Check the extreme countries before using these callouts')
for k,x,y,tx,ty in [('DNK',9.4,56.2,-4,59),('ROU',25,46,34,51)]:
    fig.add_scattergeo(lon=[x,tx],lat=[y,ty],mode='lines+markers',
        marker=dict(size=[7,0],color='black'),line=dict(width=1.5,color='black'),
        showlegend=False,hoverinfo='skip')
    fig.add_scattergeo(lon=[tx],lat=[ty],mode='text',textposition='top center',
        text=[f"<b>{names[k]} {rates[k]:.2f}%</b>"],textfont_size=17,
        showlegend=False,hoverinfo='skip')
for color,labels in [('white',[('Sweden',15,61),('Finland',26,64)]),
                     ('black',[('France',2,46),('Spain',-4,40),('Poland',19,52),
                               ('Italy',12,43),('Germany',10,51),('Ireland',-8,53)])]:
    fig.add_scattergeo(text=[a for a,b,c in labels],lon=[b for a,b,c in labels],
        lat=[c for a,b,c in labels],mode='text',textfont=dict(color=color,size=15),
        showlegend=False,hoverinfo='skip')
fig.update_geos(scope='europe',resolution=50,projection_type='mercator',
    lonaxis_range=[-13,42],lataxis_range=[33,72],showland=True,landcolor='#eee',
    showcountries=True,countrycolor='white')
fig.update_layout(width=1080,height=1250,margin=dict(t=175,b=100,l=35,r=35),
    title=dict(text='<b>Reported enterprise AI adoption across EU member states (2025)</b><br>'
    '<sup>Enterprises with 10+ persons employed in covered non-financial sectors using at least one AI technology</sup>',
    x=.035,y=.98,font_size=25),
    legend=dict(orientation='h',x=0,y=1.01,yanchor='bottom',font_size=14))
fig.add_annotation(xref='paper',yref='paper',x=0,y=0,yshift=-18,yanchor='top',
    align='left',showarrow=False,font_size=15,text=f'EU-27 benchmark {benchmark:.2f}% · Grey indicates countries outside the EU.<br>'
    'Small differences between countries may fall within survey sampling uncertainty.<br>'
    'Source: Eurostat (isoc_eb_ai), 2025 · Syed Abdullah Hasan · Plotly')
fig.write_html(path.with_suffix('.plotly.html'),config={'toImageButtonOptions':{'scale':2}})
