from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.io as pio
from html import escape

st.set_page_config(page_title='E-commerce Sales Analytics', page_icon='🛒', layout='wide')
BASE = Path(__file__).resolve().parent
PALETTE = ['#2563EB','#0D9488','#7C3AED','#D97706','#DB2777','#0891B2','#64748B','#4F46E5']
st.markdown("""
<style>
.stApp {background:#f5f7fb;color:#18243a;}
[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:1600px;padding-top:2.2rem;padding-bottom:2rem;}
[data-testid="stSidebar"] {background:#14233d;border-right:1px solid #223550;}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label,[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {color:#e1e9f7;}
[data-testid="stSidebar"] [data-testid="stRadio"] label {color:#e1e9f7;}
[data-testid="stSidebar"] [data-baseweb="select"] {color:#18243a;}
.stApp h1,.stApp h2,.stApp h3 {letter-spacing:-.035em;}
.hero {padding:28px 30px;background:linear-gradient(110deg,#14233d,#244b78);border-radius:16px;color:white;margin-bottom:10px;position:relative;overflow:hidden;}
.hero:after {content:'';position:absolute;width:290px;height:290px;border:45px solid #ffffff0b;border-radius:50%;right:-50px;top:-130px;pointer-events:none;}
.hero small {font-size:11px;font-weight:700;letter-spacing:2px;color:#9bc5ff;}
.hero h1 {color:white!important;font-size:clamp(25px,3vw,37px);margin:8px 0;line-height:1.2;}
.hero p {color:#d1deef;margin:0;font-size:14px;}
.kpi {background:white;border:1px solid #e1e7ef;border-radius:12px;padding:16px 17px;min-height:116px;box-shadow:0 3px 9px #14233d06;}
.kpi-top {display:flex;justify-content:space-between;align-items:center;gap:4px;}
.kpi-label {font-size:12px;font-weight:650;color:#52627a;}
.kpi-icon {width:32px;height:32px;border-radius:9px;display:grid;place-items:center;font-size:17px;font-weight:700;}
.kpi-value {font-size:clamp(20px,2vw,29px);font-weight:750;color:#14233d;margin:8px 0 3px;letter-spacing:-.8px;overflow-wrap:anywhere;}
.kpi-note {font-size:11px;color:#64748b;}
[data-testid="stPlotlyChart"] {background:white;border:1px solid #e1e7ef;border-radius:14px;padding:7px;box-shadow:0 3px 9px #14233d06;}
[data-testid="stMetric"] {background:white;border:1px solid #e1e7ef;padding:16px;border-radius:12px;}
.stDownloadButton button {background:#2563eb;color:white;border:0;border-radius:8px;}
.section-label {font-size:11px;color:#64748b;letter-spacing:1.5px;font-weight:700;margin:12px 0 0;}
.insight {background:white;border:1px solid #e1e7ef;border-left:3px solid #0d9488;border-radius:10px;padding:14px 17px;min-height:90px;color:#334155;font-size:14px;}
.insight strong {display:block;color:#14233d;font-size:17px;margin:5px 0;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data(source, excel=False):
    df = pd.read_excel(source) if excel else pd.read_csv(source)
    df = df.drop_duplicates().copy()
    df['Order_Date'] = pd.to_datetime(df['Order_Date'], format='mixed', dayfirst=True, errors='coerce')
    for c in ['Gender','City','Product_Category','Product_Name','Payment_Method','Order_Status']:
        if c in df: df[c] = df[c].astype('string').str.strip()
    for c in ['Customer_Age','Quantity','Sales_Amount_INR','Profit_INR','Shipping_Days','Discount_Percent']:
        df[c] = pd.to_numeric(df[c], errors='coerce')
    return df.dropna(subset=['Order_Date'])

st.sidebar.title('Commerce IQ')
st.sidebar.caption('BUSINESS INTELLIGENCE  /  01')
page = st.sidebar.radio('WORKSPACE', ['Executive overview','Sales performance','Customer insights','Order & shipping','Dataset explorer'])
st.sidebar.divider()
st.sidebar.header('Filters')
upload = st.sidebar.file_uploader('Upload CSV or cleaned Excel (optional)', type=['csv','xlsx'])
try:
    if upload is not None:
        df = load_data(upload, upload.name.endswith('.xlsx'))
    else:
        candidates = [BASE/'Ecommerce_Cleaned_Dataset.xlsx', BASE/'Ecommerce_Sales_Customer_Analysis_10000_Rows (2)(1).csv', BASE/'Ecommerce_Sales_Customer_Analysis_10000_Rows (2).csv', BASE/'ecommerce.csv']
        source = next((p for p in candidates if p.exists()), None)
        if source is None:
            st.info('Upload your dataset using the sidebar or place it alongside app.py.')
            st.stop()
        df = load_data(source, source.suffix == '.xlsx')
except Exception as exc:
    st.error(f'Unable to load dataset: {exc}')
    st.stop()
required = ['Order_ID','Order_Date','Customer_ID','Customer_Age','Gender','City','Product_Category','Product_Name','Quantity','Sales_Amount_INR','Profit_INR','Payment_Method','Order_Status','Shipping_Days','Discount_Percent']
missing = set(required) - set(df.columns)
if missing or df.empty:
    st.error(f'No valid data or missing columns: {sorted(missing)}')
    st.stop()
st.sidebar.caption(f'{len(df):,} cleaned records loaded')
start, end = df.Order_Date.min().date(), df.Order_Date.max().date()
dates = st.sidebar.date_input('Order date range', (start,end), min_value=start,max_value=end)
f = df.copy()
if isinstance(dates, (tuple,list)) and len(dates) == 2:
    f = f[f.Order_Date.dt.date.between(*dates)]
for field, label in [('City','City'),('Product_Category','Category'),('Gender','Gender'),('Payment_Method','Payment method')]:
    options = sorted(df[field].dropna().unique().tolist())
    selected = st.sidebar.multiselect(label, options)
    if selected:
        f = f[f[field].isin(selected)]
if f.empty:
    st.warning('No records match your filters.')
    st.stop()
s = f[f.Order_Status == 'Delivered'].copy()
s['Month'] = s.Order_Date.dt.to_period('M').astype(str)
orders = f.Order_ID.nunique()
delivered = s.Order_ID.nunique()
sales = s.Sales_Amount_INR.sum()
profit = s.Profit_INR.sum()
def ratio(a,b): return a/b if b else 0

def money(x): return f'₹{x:,.2f}'
def compact_money(x):
    if abs(x)>=1e7: return f'₹{x/1e7:,.2f} Cr'
    if abs(x)>=1e5: return f'₹{x/1e5:,.2f} L'
    return f'₹{x:,.0f}'

st.markdown(f'<div class="hero"><small>COMMERCE IQ / ANALYTICS STUDIO</small><h1>{escape(page)}</h1><p>E-commerce sales &amp; customer analytics &nbsp; · &nbsp; {len(f):,} matching records &nbsp; · &nbsp; {start:%b %Y} – {end:%b %Y} (source coverage)</p></div>', unsafe_allow_html=True)

def kpis():
    metrics=[('Total revenue',compact_money(sales),'₹','#2563EB','Delivered sales'),('Net profit',compact_money(profit),'↗','#0D9488','Delivered orders'),('Total orders',f'{orders:,}','#','#7C3AED','All order statuses'),('Unique customers',f'{f.Customer_ID.nunique():,}','◎','#D97706','All matching customers'),('Units sold',f'{s.Quantity.sum():,.0f}','▦','#0891B2','Delivered quantity'),('Average order value',compact_money(ratio(sales,delivered)),'₹','#4F46E5','Per delivered order'),('Profit margin',f'{ratio(profit,sales)*100:.2f}%','%','#0D9488','Profit / revenue'),('Delivery rate',f'{ratio(delivered,orders)*100:.2f}%','✓','#DB2777','Delivered / all orders')]
    for i in range(0,8,4):
        for col,(label,value,icon,color,note) in zip(st.columns(4),metrics[i:i+4]):
            col.markdown(f'<div class="kpi"><div class="kpi-top"><span class="kpi-label">{escape(label)}</span><span class="kpi-icon" style="color:{color};background:{color}15">{escape(icon)}</span></div><div class="kpi-value">{escape(value)}</div><div class="kpi-note">{escape(note)}</div></div>',unsafe_allow_html=True)
    st.caption(f'Exact delivered revenue: {money(sales)} · Exact profit: {money(profit)}')

import copy
pio.templates['commerce'] = copy.deepcopy(pio.templates['plotly_white'])
pio.templates['commerce'].layout.colorway = PALETTE
pio.templates.default = 'commerce'

def chart(fig):
    fig.update_layout(margin=dict(l=24,r=24,t=65,b=30), height=350, legend_title_text='', paper_bgcolor='white', plot_bgcolor='white', font=dict(family='Inter, Arial, sans-serif',size=13,color='#334155'), title_font=dict(size=16,color='#14233d'), title_x=0.04, hoverlabel=dict(bgcolor='#172554',font_color='white'))
    fig.update_xaxes(gridcolor='#eef2f7', title_font=dict(size=12))
    fig.update_yaxes(gridcolor='#eef2f7', title_font=dict(size=12))
    fig.update_traces(selector=dict(type='bar'), marker_line_width=0)
    fig.update_traces(selector=dict(type='pie'), marker=dict(line=dict(color='white',width=2)))
    fig.update_traces(selector=dict(type='scatter', mode='lines+markers'), line=dict(width=3), marker=dict(size=7))
    if any(t.type=='bar' for t in fig.data):
        fig.update_layout(coloraxis_showscale=False)
    fig.for_each_xaxis(lambda ax: ax.update(title_text={'Sales_Amount_INR':'Revenue (₹)','Profit_INR':'Profit (₹)','Shipping_Days':'Shipping days','Customer_Age':'Age (years)','Product_Category':'Category','Product_Name':'Product','Customer_ID':'Customer'}.get(ax.title.text,ax.title.text)))
    fig.for_each_yaxis(lambda ax: ax.update(title_text={'Sales_Amount_INR':'Revenue (₹)','Profit_INR':'Profit (₹)','Shipping_Days':'Shipping days','Product_Category':'Category','Product_Name':'Product','Customer_ID':'Customer'}.get(ax.title.text,ax.title.text)))
    st.plotly_chart(fig, use_container_width=True, theme=None, config={'displaylogo':False})

def group(data,key,value):
    return data.groupby(key, as_index=False)[value].sum().sort_values(value,ascending=False)

def counts(data,key):
    return data[key].value_counts().rename_axis(key).reset_index(name='Count')

def bars(data,key,value,title,horizontal=False):
    if horizontal:
        return px.bar(data.sort_values(value), x=value,y=key,orientation='h',title=title,color=value,color_continuous_scale=['#93c5fd','#1d4ed8'])
    return px.bar(data,x=key,y=value,title=title,color=key,color_discrete_sequence=PALETTE).update_layout(showlegend=False)

if page == 'Executive overview':
    kpis()
    st.subheader('Performance at a glance')
    if not s.empty:
        monthly=s.groupby('Month',as_index=False).Sales_Amount_INR.sum().sort_values('Month')
        a,b=st.columns([2,1])
        with a:
            fig=px.area(monthly,x='Month',y='Sales_Amount_INR',title='Revenue over time',labels={'Month':'Month','Sales_Amount_INR':'Revenue (₹)'})
            fig.update_traces(line_color='#2563EB',fillcolor='rgba(37,99,235,0.12)')
            chart(fig)
        with b:
            chart(px.pie(counts(f,'Order_Status'),names='Order_Status',values='Count',hole=.68,title='Order fulfillment',color='Order_Status',color_discrete_map={'Delivered':'#0D9488','Returned':'#D97706','Cancelled':'#DB2777','Pending':'#64748B'}))
        a,b=st.columns(2)
        with a: chart(bars(group(s,'Product_Category','Sales_Amount_INR'),'Product_Category','Sales_Amount_INR','Revenue by category',True))
        with b: chart(bars(group(s,'City','Sales_Amount_INR').head(8),'City','Sales_Amount_INR','Top cities by revenue',True))
        st.subheader('Business insights')
        top=group(s,'Product_Category','Sales_Amount_INR').iloc[0]
        city=group(s,'City','Sales_Amount_INR').iloc[0]
        best=monthly.loc[monthly.Sales_Amount_INR.idxmax()]
        for col,(label,value,note) in zip(st.columns(3),[('Leading category',top.Product_Category,compact_money(top.Sales_Amount_INR)),('Top market',city.City,compact_money(city.Sales_Amount_INR)),('Peak revenue month',best.Month,compact_money(best.Sales_Amount_INR))]):
            col.markdown(f'<div class="insight">{escape(str(label))}<strong>{escape(str(value))}</strong>{escape(note)} in delivered revenue</div>',unsafe_allow_html=True)
    else: st.info('No delivered orders match the filters.')

if page == 'Sales performance':
    if s.empty:
        st.info('No delivered orders match the filters.')
    else:
        monthly = s.groupby('Month',as_index=False).Sales_Amount_INR.sum().sort_values('Month')
        chart(px.line(monthly,x='Month',y='Sales_Amount_INR',markers=True,title='Monthly revenue trend'))
        a,b=st.columns(2)
        with a: chart(bars(group(s,'Product_Category','Sales_Amount_INR'),'Product_Category','Sales_Amount_INR','Category-wise sales'))
        with b: chart(bars(group(s,'Product_Name','Sales_Amount_INR').head(10),'Product_Name','Sales_Amount_INR','Top 10 products by revenue',True))
        a,b=st.columns(2)
        with a: chart(bars(group(s,'City','Sales_Amount_INR'),'City','Sales_Amount_INR','City-wise revenue',True))
        with b:
            cat=s.groupby('Product_Category',as_index=False)[['Sales_Amount_INR','Profit_INR']].sum()
            chart(px.bar(cat,x='Product_Category',y=['Sales_Amount_INR','Profit_INR'],barmode='group',title='Category sales vs profit'))
        chart(px.scatter(s,x='Sales_Amount_INR',y='Profit_INR',color='Product_Category',title='Sales vs profit',opacity=.5))
if page == 'Customer insights':
    a,b=st.columns(2)
    with a: chart(px.histogram(f,x='Customer_Age',nbins=10,title='Customer age distribution (order records)'))
    with b: chart(px.pie(counts(f,'Gender'),names='Gender',values='Count',hole=.45,title='Orders by gender'))
    if not s.empty:
        customers=group(s,'Customer_ID','Sales_Amount_INR')
        customers['Segment']=customers.Sales_Amount_INR.apply(lambda x:'High Value' if x>=50000 else ('Medium Value' if x>=20000 else 'Low Value'))
        a,b=st.columns(2)
        with a: chart(bars(customers.head(10),'Customer_ID','Sales_Amount_INR','Top 10 customers by spending',True))
        with b: chart(px.pie(counts(customers,'Segment'),names='Segment',values='Count',hole=.45,title='Customer segmentation'))
        st.caption('Segments: High ≥ ₹50,000; Medium ₹20,000–49,999.99; Low < ₹20,000 in delivered sales within the selected filters.')
if page == 'Order & shipping':
    a,b,c=st.columns(3)
    a.metric('Return rate',f"{ratio(f.loc[f.Order_Status=='Returned','Order_ID'].nunique(),orders)*100:.2f}%")
    b.metric('Cancellation rate',f"{ratio(f.loc[f.Order_Status=='Cancelled','Order_ID'].nunique(),orders)*100:.2f}%")
    c.metric('Average shipping days',f'{s.Shipping_Days.mean():.2f}' if not s.empty else 'N/A')
    a,b=st.columns(2)
    with a: chart(px.pie(counts(f,'Payment_Method'),names='Payment_Method',values='Count',title='Payment method distribution'))
    with b: chart(px.pie(counts(f,'Order_Status'),names='Order_Status',values='Count',hole=.5,title='Order status distribution'))
    if not s.empty:
        shipping=s.groupby('City',as_index=False).Shipping_Days.mean()
        chart(bars(shipping,'City','Shipping_Days','Average shipping days by city',True))
if page == 'Dataset explorer':
    st.subheader('Filtered dataset')
    st.write(f'{len(f):,} records | {len(f.columns)} columns')
    st.dataframe(f,use_container_width=True,hide_index=True)
    st.download_button('Download filtered CSV',f.to_csv(index=False).encode('utf-8'),'filtered_ecommerce_data.csv','text/csv')

st.markdown('---')
st.caption('COMMERCE IQ • E-commerce analytics portfolio project • Built with Python, Streamlit & Plotly')
