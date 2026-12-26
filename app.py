from pathlib import Path
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from scipy.stats import norm
st.set_page_config(page_title='Night Delivery Intelligence',layout='wide',initial_sidebar_state='expanded')
@st.cache_data
def load():
    p=Path(__file__).parent/'data'
    return tuple(pd.read_csv(p/f) for f in ['dashboard_orders.csv.gz','dashboard_fixed_cost.csv','dashboard_experiment.csv.gz'])
o,f,e=load()
st.title('Night Delivery Intelligence')
st.caption('28 September – 22 November 2026 | Delivered orders | INR')
st.info('**LAUNCH DECISION · MODIFY** — Pilot 12 AM–2 AM in Bengaluru and Mumbai, subject to verified fixed-cost savings. Avoid unconditional free delivery.')
st.caption('Full launch assessment (not affected by filters): 29,343 night orders | ₹1.39 Cr night GMV | −₹7.15 L contribution | −₹24.36/order | 85.72% repeat | 80.31% on-time.')
filters={}
st.sidebar.header('Dashboard filters')
def reset_filters():
    for col in ['city','hour_band','week','experiment_group']:
        st.session_state['filter_'+col]=sorted(o[col].unique().tolist())
st.sidebar.button('Reset all filters',on_click=reset_filters,use_container_width=True)
for col,label in [('city','City'),('hour_band','Hour band'),('week','Week'),('experiment_group','Experiment group')]:
    opts=sorted(o[col].unique().tolist()); filters[col]=st.sidebar.multiselect(label,opts,default=opts,key="filter_"+col)
def select(d,filters):
    for k,v in filters.items():
        if k in d.columns: d=d[d[k].isin(v)]
    return d
x=select(o,filters); z=select(f,filters)
def metrics(x,z):
    n=len(x); g=x.gmv.sum(); fixed=z.allocated_fixed_cost.sum(); c=x.contribution_before_fixed.sum()-fixed
    return {'Orders':n,'GMV':g,'AOV':g/n if n else np.nan,'Margin / order':c/n if n else np.nan,'Repeat rate':x.groupby('customer_id').size().ge(2).mean()*100,'On-time':x.on_time.mean()*100,'Contribution':c,'Fixed cost':fixed,'Refunded GMV %':100*x.refund_amount.sum()/g if g else np.nan}
m=metrics(x,z)
def money(v):
    sign='−' if v<0 else ''
    v=abs(v)
    return sign+'₹'+(f'{v/1e7:.2f} Cr' if v>=1e7 else f'{v/1e5:.2f} L' if v>=1e5 else f'{v:,.2f}')
def table(df):
    st.dataframe(df.round(2),hide_index=True,use_container_width=True)

for box,(k,fmt) in zip(st.columns(6), [('Orders',',.0f'),('GMV',',.0f'),('AOV',',.2f'),('Margin / order',',.2f'),('Repeat rate','.2f'),('On-time','.2f')]):
    v=m[k]; box.metric(k, '—' if pd.isna(v) else money(v) if k=='GMV' else ('₹' if k in ['GMV','AOV','Margin / order'] else '')+format(v,fmt)+('%' if k in ['Repeat rate','On-time'] else ''))
st.caption('Margin / order includes allocated night fixed costs. Repeat rate is the share of active customers with at least two orders in the selected slice.')
def breakdown(key,a=x,b=z):
    vals=sorted(set(a[key]).union(b[key] if key in b else [])); rows=[]
    for v in vals:
        rows.append({key:v,**metrics(a[a[key]==v],b[b[key]==v] if key in b else b.iloc[:0])})
    return pd.DataFrame(rows,columns=[key,*m.keys()])
def chart(d,key,val,kind='bar'):
    if d.empty: st.info('No data for this selection.'); return
    if kind=='line':
        fig=px.line(d,x=key,y=val,markers=True)
        fig.update_traces(line_color='#38BDF8')
    else:
        fig=px.bar(d,x=key,y=val)
        colors=['#16A34A' if v>=0 else '#EF4444' for v in d[val]] if 'Margin' in val else '#38BDF8'
        fig.update_traces(marker_color=colors,texttemplate='%{y:,.2f}' if val not in ['Orders','GMV'] else '%{y:.3s}',textposition='outside',cliponaxis=False)
    if 'Margin' in val or 'uplift' in val: fig.add_hline(y=0,line_color='#94A3B8')
    if key in ['week','hour']: fig.update_xaxes(dtick=1 if key=='week' else 2)
    if val in ['Repeat rate','On-time']: fig.update_yaxes(range=[0,110],ticksuffix='%')
    fig.update_layout(height=360,margin=dict(l=10,r=10,t=35,b=10),showlegend=False)
    st.plotly_chart(fig,use_container_width=True)

a,b,c,d=st.tabs(['Executive overview','Demand & profitability','Customer & operations','Experiment readout'])
with a:
    l,r=st.columns(2)
    with l: st.subheader('Weekly orders'); chart(breakdown('week'),'week','Orders','line')
    with r: st.subheader('City GMV'); chart(breakdown('city'),'city','GMV')
    table(breakdown('city'))
with b:
    l,r=st.columns(2)
    with l: st.subheader('Day vs night margin'); chart(breakdown('hour_band'),'hour_band','Margin / order')
    with r: st.subheader('City margin'); chart(breakdown('city'),'city','Margin / order')
    st.subheader('Drill-down: city → store → hour')
    cities=sorted(set(x.city).union(z.city)); city=st.selectbox('Drill-down city',cities) if cities else None
    if city:
        xx=x[x.city==city]; zz=z[z.city==city]; table(breakdown('store_id',xx,zz))
        stores=sorted(set(xx.store_id).union(zz.store_id)); store=st.selectbox('Drill-down store',stores)
        h=xx[xx.store_id==store].groupby('hour').agg(Orders=('gmv','size'),GMV=('gmv','sum'),Contribution_before_fixed=('contribution_before_fixed','sum')).reset_index(); chart(h,'hour','Orders'); table(h)
    st.caption('Hourly drill-down excludes fixed costs because the cost sheet defines them per store-night, not per hour.')
with c:
    l,r=st.columns(2)
    with l: st.subheader('Repeat rate by city'); chart(breakdown('city'),'city','Repeat rate')
    with r: st.subheader('On-time delivery by hour band'); chart(breakdown('hour_band'),'hour_band','On-time')
    table(breakdown('week')[['week','Repeat rate','On-time','Refunded GMV %','AOV']])
with d:
    st.subheader('Free delivery vs control')
    st.caption('Experiment uses night orders and all assigned customers. City refers to customer home city here; the other tabs use order city. Shared fixed costs are excluded. Group filter applies to KPI cards and other tabs; both groups are retained here for comparison.')
    pop=e[e.city.isin(filters['city'])]; night=o[(o.hour_band=='Night') & o.week.isin(filters['week']) & o.customer_id.isin(pop.customer_id)]
    if 'Night' not in filters['hour_band']: st.info('Select Night to view the experiment.')
    elif pop.empty or not filters['week']: st.info('Select cities and weeks.')
    else:
        agg=night.groupby('customer_id').agg(orders=('gmv','size'),gmv=('gmv','sum'),contribution=('contribution_before_fixed','sum'),revenue=('net_revenue','sum'))
        p=pop.join(agg,on='customer_id').fillna(0); p['converted']=(p.orders>0).astype(int)
        rows=[]
        for label,num,den,scale in [('Conversion %','converted',None,100),('Orders / assigned user','orders',None,1),('AOV','gmv','orders',1),('Contribution / order','contribution','orders',1),('Contribution / user','contribution',None,1),('Contribution margin %','contribution','revenue',100)]:
            est=[]
            for group in ['control','free_delivery']:
                q=p[p.experiment_group==group]; v=q[num].to_numpy(float); w=q[den].to_numpy(float) if den else np.ones(len(q)); ratio=v.mean()/w.mean() if len(q) and w.mean()!=0 else np.nan; var=((v-ratio*w)/w.mean()).var(ddof=1)/len(q) if len(q)>1 and w.mean()!=0 else np.nan; est.append((ratio*scale,var*scale**2))
            (cv,cs),(tv,ts)=est; diff=tv-cv; se=np.sqrt(cs+ts); rows.append([label,cv,tv,diff,diff-1.96*se,diff+1.96*se,2*norm.sf(abs(diff/se)) if se>0 else np.nan])
        results=pd.DataFrame(rows,columns=['Metric','Control','Free delivery','Difference','95% CI low','95% CI high','p-value'])
        results['Significance']=results['p-value'].map(lambda v: '—' if pd.isna(v) else 'Significant' if v<0.05 else 'Not significant')
        results['p-value']=results['p-value'].map(lambda v: '—' if pd.isna(v) else '<0.0001' if v<0.0001 else f'{v:.4f}')
        st.dataframe(results.round(4),hide_index=True,use_container_width=True)
        counts=pop.experiment_group.value_counts(); weekly=night.groupby(['week','experiment_group']).size().unstack(fill_value=0).reindex(index=filters['week'],columns=['control','free_delivery'],fill_value=0).div(counts,axis=1); weekly['Frequency uplift %']=100*(weekly.free_delivery/weekly.control.replace(0,np.nan)-1); chart(weekly.reset_index(),'week','Frequency uplift %','line')
        st.caption('Customer-level normal approximation confidence intervals; weekly uplift is descriptive. Significance uses an unadjusted 5% threshold.')
        st.info('Full experiment novelty test (all cities and weeks): treatment effect on late-minus-early weekly frequency = −0.0119 orders/customer; 95% CI [−0.0159, −0.0079], p < 0.0001. Consistent with a fading novelty effect, not proof of its mechanism.')
with st.expander('Methodology and limitations'):
    st.write('Revenue = 22% × (GMV − discount − refund) + delivery fee. Night fixed costs are allocated by group order share per store-night, equally when there are no orders. This is an accounting assumption, not causal attribution. GMV is gross; refunds are reported separately.')
