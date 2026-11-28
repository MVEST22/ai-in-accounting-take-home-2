"""Render from reviewed labels: python report.py month input.csv labels note.txt output.html [previous.csv]."""
from collections import Counter
from html import escape
from pathlib import Path
from string import Template
from datetime import date,timedelta
import sys
from metrics import summarize
from show import reviews

themes=dict(p='Product performance',e='Ease of use and fit',s='Sensory experience and appearance',c='Comfort, irritation, and safety concerns',q='Quality and durability',v='Price and value',a='Accuracy of the product description',l='Packaging, delivery, and service')
sent={'+':'Positive','-':'Negative','0':'Neutral','~':'Mixed'}
def table(headers,rows):
    return '<table><thead><tr>'+''.join('<th>'+escape(str(c))+'</th>' for c in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(str(c))+'</td>' for c in row)+'</tr>' for row in rows)+'</tbody></table>'
def render(month,source,labels,note,dest,previous=None):
    m=summarize(source,month)
    data=dict(reviews(source))
    codes={}
    for line in Path(labels).read_text().splitlines():
        n,*tags=line.split()
        i=int(n)
        if i in codes or len(set(t[0] for t in tags))!=len(tags): raise ValueError(line)
        codes[i]=tags
    if codes.keys()!=data.keys() or len(data)!=m['reviews']: raise ValueError('Review coverage mismatch')
    counts=Counter()
    evidence=[]
    for i,r in data.items():
        names=[]
        for theme,pol in codes[i]:
            names.append(themes[theme]+' · '+sent[pol])
            counts[theme,pol]+=1
        evidence.append('<details><summary>'+month+' #'+str(i)+' — '+('; '.join(names) or 'No approved aspect identified')+'</summary><blockquote><b>'+escape(r['title'])+'</b><br>'+escape(r['text']).replace('&lt;br /&gt;','<br>')+'</blockquote></details>')
    rows=[]
    for k,name in themes.items():
        cells=[counts[k,p] for p in sent]
        total=sum(cells)
        rows.append([name,total,f'{100*total/len(data):.1f}%',*cells])
    rows.sort(key=lambda r:-r[1])
    prior=summarize(previous,(date.fromisoformat(month+'-01')-timedelta(days=1)).strftime('%Y-%m')) if previous else None
    metrics=[]
    for key,label,unit in [('reviews','Retained reviews',''),('average_rating','Average rating',' stars'),('low_percent','One- and two-star reviews','%')]:
        value=m[key]
        delta=value-prior[key] if prior else None
        metrics.append([label,str(value) if key=='reviews' else f'{value:.2f}'+unit,'Unavailable' if delta is None else (f'{delta:+d}' if key=='reviews' else f'{delta:+.2f}'+(' pp' if key=='low_percent' else ' stars'))])
    metric_html=table(['Metric','This month','Change from previous month'],metrics)+f"<p>{m['reviews']+m['duplicates_removed']} source rows, {m['duplicates_removed']} exact duplicates removed, {m['low_reviews']} low-rated reviews.</p>"
    top=rows[0]
    summary=f"<p>{top[0]} was the most frequently mentioned theme ({top[1]} reviews, {top[2]}). Of those reviews, {top[3]} were positive, {top[4]} negative, {top[5]} neutral and {top[6]} mixed.</p>"
    template=Template(Path(__file__).with_name('template.html').read_text())
    Path(dest).write_text(template.substitute(month=date.fromisoformat(month+'-01').strftime('%B %Y'),metrics=metric_html,summary=summary,table=table(['Theme','Reviews','Share',*sent.values()],rows),n=len(data),note=escape(Path(note).read_text().strip()),evidence=''.join(evidence)))
    print(m,rows)
if __name__=='__main__':render(*sys.argv[1:])
