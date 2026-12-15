import os, hmac, json, io, csv
from pathlib import Path
from datetime import datetime, timedelta, timezone, date
from collections import Counter, defaultdict
from flask import Flask, request, Response, render_template_string, send_file
from dotenv import load_dotenv
import mysql.connector

BASE = Path(__file__).resolve().parent
load_dotenv(BASE / '.env')
app = Flask(__name__)
CAT = json.loads((BASE / 'catalog.json').read_text(encoding='utf-8'))

def period():
    today = datetime.now(timezone(timedelta(hours=4))).date()
    choice = request.args.get('period','all')
    if choice == 'all': return choice, None, None
    if choice in ('today','7','30'):
        return choice, today-timedelta(days=(1 if choice=='today' else int(choice))-1), today
    if choice == 'custom':
        start,end = date.fromisoformat(request.args.get('start','')),date.fromisoformat(request.args.get('end',''))
        if start>end: raise ValueError('Start must precede end')
        return choice,start,end
    raise ValueError('Invalid period')

def analytics(start=None,end=None):
    conn = mysql.connector.connect(host=os.getenv('DB_HOST','localhost'), user=os.environ['DB_USER'], password=os.environ['DB_PASSWORD'], database='al_mirfa', time_zone='+04:00')
    cur = conn.cursor(dictionary=True)
    def query(sql,args=()):
        cur.execute(sql,args)
        return cur.fetchall()
    def filt(col):
        return (f' WHERE {col} BETWEEN %s AND %s',(start,end)) if start else ('',())
    try:
        w,args=filt('DATE(created_at)'); users=query('SELECT COUNT(*) AS n FROM users'+w,args)[0]['n']
        w,args=filt('DATE(logged_in_at)'); logins=query('SELECT COUNT(*) AS n FROM login_history'+w,args)[0]['n']
        w,args=filt('visit_day'); visits=query('SELECT user_id, checkpoint_id, visit_day FROM visits'+w,args)
        w,args=filt('reward_day'); rewards=query('SELECT COUNT(*) AS n, COUNT(redeemed_at) AS used FROM rewards'+w,args)[0]
        places=query('SELECT id,name FROM checkpoints')
        counts=Counter(v['checkpoint_id'] for v in visits); unique=defaultdict(set)
        for v in visits: unique[v['checkpoint_id']].add(v['user_id'])
        for p in places: p.update(visits=counts[p['id']],visitors=len(unique[p['id']]))
        places.sort(key=lambda p:(-p['visits'],p['name']))
    finally:
        cur.close(); conn.close()
    groups = defaultdict(set)
    daily = Counter(); monthly = Counter()
    for v in visits:
        if v['visit_day']:
            d = v['visit_day'].isoformat(); daily[d]+=1; monthly[d[:7]]+=1
            groups[(v['user_id'],d)].add(v['checkpoint_id'])
    journeys = [(t['name'],sum(set(t['ids']) <= ids for ids in groups.values())) for t in CAT['trails']]
    today = datetime.now(timezone(timedelta(hours=4))).date()
    days = sorted(daily.items())
    if start and (end-start).days <= 366: days=[((start+timedelta(days=i)).isoformat(),daily[(start+timedelta(days=i)).isoformat()]) for i in range((end-start).days+1)]
    n, used = rewards['n'], rewards['used']
    active = len({v['user_id'] for v in visits})
    repeat = sum(n>1 for n in Counter(u for u,d in groups).values())
    completed = sum(x[1] for x in journeys)
    average_stamps = round(len(visits)/active, 2) if active else 0
    return dict(active=active, repeat=repeat, completed=completed, average_stamps=average_stamps, reward_total=n, reward_used=used, reward_rate=round(100*used/n,1) if n else 0, monthpeak=max([v for v in monthly.values()]+[1]), opportunities=[p for p in places if not p['visits']], cards=[('Registered explorers',users),('Repeat explorers',sum(n>1 for n in Counter(u for u,d in groups).values())),('Login events',logins),('Checkpoint stamps',len(visits)),('Stamps per active explorer',average_stamps),('Unique active explorers',len({v['user_id'] for v in visits})),('Rewards unlocked',n),('Rewards redeemed',used),('Unredeemed rewards',n-used),('Redemption rate',f'{100*used/n:.1f}%' if n else '0%'),('Completed daily journeys',sum(x[1] for x in journeys))],places=places,journeys=journeys,days=days,months=sorted(monthly.items(),reverse=True),peak=max([p['visits'] for p in places]+[1]),daypeak=max([n for _,n in days]+[1]),journeypeak=max([n for _,n in journeys]+[1]),updated=datetime.now(timezone(timedelta(hours=4))).strftime('%d %b %Y, %H:%M UAE'))

PAGE = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Al Mirfa | Tourism Intelligence</title><style>
*{box-sizing:border-box}body{margin:0;background:#eee8da;color:#123c32;font:15px system-ui,sans-serif}header{background:#123c32;color:#e8c583;padding:28px max(20px,calc((100% - 1120px)/2));}h1{margin:0;font-size:28px}header p{margin:8px 0}main{max-width:1160px;margin:auto;padding:20px}.top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:18px 0}.card,section{background:#faf6ed;border:1px solid #d9ceba;border-radius:14px;padding:18px}.card strong{display:block;font-size:30px;margin-top:8px}.muted,small{color:#79694f}.panels{display:grid;grid-template-columns:1fr 1fr;gap:16px}h2{font-size:19px;margin:0 0 16px}section{margin-bottom:16px}.barrow{margin:12px 0}.label{display:flex;justify-content:space-between;gap:8px}.track{height:9px;background:#e5dccb;border-radius:10px;overflow:hidden;margin-top:6px}.fill{height:100%;background:#34765a;border-radius:10px}table{width:100%;border-collapse:collapse}td,th{text-align:left;padding:9px 5px;border-bottom:1px solid #ddd5c4}td:not(:first-child),th:not(:first-child){text-align:right}a.button{background:#123c32;color:white;text-decoration:none;padding:10px 18px;border-radius:24px}footer{padding:12px 0;color:#79694f}@media(max-width:700px){.panels{grid-template-columns:1fr}main{padding:12px}}
 .report-panel{margin-top:16px;padding:18px}.report-panel label{display:block;font-weight:600;margin-bottom:10px}.report-panel select{width:100%;border:1px solid #d9ceba;border-radius:24px;background:#faf6ed;color:#123c32;padding:11px 16px;font:inherit}.report-panel hr{border:0;border-top:1px solid #d9ceba;margin:20px 0}.download-heading{display:flex;justify-content:flex-end;align-items:center;gap:8px;font-size:16px;margin:0 0 16px}.download-heading svg,.download-card svg{fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;width:20px;height:20px}.download-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.download-card{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:9px;min-height:106px;padding:10px 4px;border:1px solid #d9ceba;border-radius:9px;text-decoration:none;color:#123c32}.download-card svg{color:var(--accent);width:24px;height:24px}.download-card:hover,.download-card:focus-visible{background:#efe7d5;border-color:var(--accent)}#customDates:not([hidden]){display:flex;flex-wrap:wrap;gap:12px;align-items:end;margin-top:12px}#customDates label{margin:0}#customDates input,#customDates button{display:block;font:inherit;padding:8px;border:1px solid #d9ceba;border-radius:8px;background:#faf6ed;color:#123c32}
.panels{align-items:start}.panels>div{min-width:0}.engagement-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.engagement-grid div{background:#f2ecdf;border-radius:10px;padding:12px}.engagement-grid strong{display:block;font-size:24px;margin-top:5px}.donut{width:160px;aspect-ratio:1;border-radius:50%;margin:18px auto;display:grid;place-items:center;background:conic-gradient(#34765a 0 var(--rate),#e8c583 var(--rate) 100%)}.donut.empty{background:#ddd5c4}.donut-center{width:76%;aspect-ratio:1;border-radius:50%;background:#faf6ed;display:flex;flex-direction:column;align-items:center;justify-content:center}.donut-center strong{font-size:27px}.legend{display:flex;justify-content:center;gap:16px;flex-wrap:wrap}.opportunity-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:12px}.opportunity-list div{padding:8px;border:1px solid #d9ceba;border-radius:8px;font-size:13px}.opportunity-list small{display:block}.monthly-track{margin:8px 0 14px}.panels section{min-width:0}@media(max-width:400px){.opportunity-list{grid-template-columns:1fr}}

.balanced-panels{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;align-items:start;margin-bottom:16px}.panel-stack{display:flex;flex-direction:column;gap:16px;min-width:0}.panel-stack section{margin:0;min-width:0}.panel-stack .barrow{margin:9px 0}.panel-stack .opportunity-list{grid-template-columns:repeat(2,minmax(0,1fr))}.panel-stack .opportunity-list div{padding:6px 8px}.panel-stack .donut{width:180px;max-width:100%}@media(max-width:700px){.balanced-panels{grid-template-columns:1fr}}@media(max-width:400px){.panel-stack .opportunity-list{grid-template-columns:1fr}}
.download-card{padding:16px 12px;text-align:center;justify-content:flex-start}.download-purpose{border-top:1px solid #d9ceba;padding-top:10px;width:100%;font-size:13px;line-height:1.45}.download-purpose b,.download-purpose span{display:block}.download-purpose span{color:#79694f;margin-top:5px}@media(max-width:480px){.download-grid{grid-template-columns:1fr}.download-card{min-height:0}}</style><header><small style="color:#e8c583">THE AL MIRFA APP / ADMIN</small><h1>Tourism Intelligence Dashboard</h1><p>Visitor engagement &amp; local business performance</p></header><main><div class="top"><div><b>Live database overview</b><br><small>Updated {{updated}} · Pilot data</small></div><a class="button" href="{{refresh}}">Refresh data</a></div><section class="report-panel"><form method="get" id="periodForm"><label for="period">Reporting period</label><select id="period" name="period" onchange="changePeriod()">{% for v,l in [('all','All time'),('today','Today'),('7','Last 7 days'),('30','Last 30 days'),('custom','Custom date range')] %}<option value="{{v}}" {% if choice==v %}selected{% endif %}>{{l}}</option>{% endfor %}</select><div id="customDates" {% if choice!='custom' %}hidden{% endif %}><label>From <input type="date" name="start" value="{{start or ''}}"></label><label>To <input type="date" name="end" value="{{end or ''}}"></label><button type="submit">Apply</button></div></form><hr><h2 class="download-heading"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg> Download Reports</h2><div class="download-grid">{% for fmt,label,color in [('xlsx','Excel','#287257'),('csv','CSV','#397e91'),('pdf','PDF','#b45340')] %}<a class="download-card" href="/export/{{fmt}}?{{qs}}" aria-label="Download {{label}} report" style="--accent:{{color}}"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/>{% if fmt=='xlsx' %}<path d="M5 9h14M12 3v18"/>{% else %}<path d="M9 9h6M9 13h6"/>{% endif %}</svg><strong>{{label}}</strong><small>.{{fmt}}</small><div class="download-purpose"><b>{{ {'xlsx':'Business & tourism analysts','csv':'Data analysts & developers','pdf':'Managers & stakeholders'}[fmt] }}</b><span>{{ {'xlsx':'Compare statistics and create charts.','csv':'Import into Python, Power BI or Tableau.','pdf':'Read, print and share tourism reports.'}[fmt] }}</span></div></a>{% endfor %}</div><hr><small>{{period_label}} · Redemptions are lifetime status of rewards earned in this period.</small></section><script>function changePeriod(){const custom=document.getElementById('period').value==='custom';document.getElementById('customDates').hidden=!custom;if(!custom)document.getElementById('periodForm').submit();} </script><div class="cards">{% for label,value in cards %}<div class="card"><small>{{label}}</small><strong>{{value}}</strong></div>{% endfor %}</div><div class="balanced-panels"><div class="panel-stack"><section><h2>Attraction popularity</h2><small>All recorded stamps, including repeat days</small>{% for p in places %}<div class="barrow"><div class="label"><span>{{p.name}}</span><b>{{p.visits}}</b></div><div class="track"><div class="fill" style="width:{{100*p.visits/peak}}%"></div></div></div>{% endfor %}</section><section><h2>Tourism opportunities</h2><small>{{opportunities|length}} attractions with no recorded visits in this period</small><div class="opportunity-list">{% for p in opportunities %}<div>{{p.name}}<small>0 visits</small></div>{% else %}<p>Every attraction has recorded activity.</p>{% endfor %}</div></section><section><h2>Journey completions</h2><small>All required checkpoints on the same UAE calendar day</small>{% for name,n in journeys %}<div class="barrow"><div class="label"><span>{{name}}</span><b>{{n}}</b></div><div class="track"><div class="fill" style="width:{{100*n/journeypeak}}%"></div></div></div>{% endfor %}</section></div><div class="panel-stack"><section><h2>Daily activity · selected period</h2>{% for day,n in days %}<div class="barrow"><div class="label"><span>{{day}}</span><b>{{n}}</b></div><div class="track"><div class="fill" style="width:{{100*n/daypeak}}%"></div></div></div>{% endfor %}</section><section><h2>Monthly activity</h2>{% for month,n in months %}<div class="label"><span>{{month}}</span><b>{{n}} stamps</b></div><div class="track monthly-track"><div class="fill" style="width:{{100*n/monthpeak}}%"></div></div>{% else %}<p class="muted">No activity in this period.</p>{% endfor %}</section><section><h2>Reward performance</h2><div class="donut {% if not reward_total %}empty{% endif %}" style="--rate:{{reward_rate}}%" role="img" aria-label="{{reward_used}} redeemed out of {{reward_total}} rewards"><div class="donut-center"><strong>{{reward_rate}}%</strong><small>Redemption rate</small></div></div><div class="legend"><span style="color:#287257">&#9679; Redeemed: {{reward_used}}</span><span style="color:#876520">&#9679; Unredeemed: {{reward_total-reward_used}}</span></div><p class="muted">{% if not reward_total %}No rewards earned in this period.{% else %}Status of rewards earned in the selected period; unredeemed includes pending vouchers.{% endif %}</p></section><section><h2>Visitor engagement</h2><div class="engagement-grid"><div><small>Active explorers</small><strong>{{active}}</strong></div><div><small>Stamps per explorer</small><strong>{{average_stamps}}</strong></div><div><small>Repeat explorers</small><strong>{{repeat}}</strong></div><div><small>Journey completions</small><strong>{{completed}}</strong></div></div><p class="muted">Repeat explorers collected stamps on more than one UAE calendar day.</p></section><section><h2>Unique visitors by attraction</h2><table><tr><th>Attraction</th><th>Visitors</th><th>Stamps</th></tr>{% for p in places %}<tr><td>{{p.name}}</td><td>{{p.visitors}}</td><td>{{p.visits}}</td></tr>{% endfor %}</table></section></div></div><footer>Recorded QR activity, not independently verified physical visits. Unredeemed rewards include pending vouchers. No personal visitor details displayed.</footer></main></html>'''

@app.before_request
def protect():
    password = os.getenv('ADMIN_PASSWORD','')
    if len(password)<12:
        return 'Configure ADMIN_PASSWORD (12+ characters) in .env',503
    auth = request.authorization
    if not auth or auth.username!='admin' or not hmac.compare_digest((auth.password or '').encode(),password.encode()):
        return Response('Admin sign-in required',401,{'WWW-Authenticate':'Basic realm="Al Mirfa Admin"'})
@app.get('/')
def dashboard():
    try:
        choice,start,end=period()
        from urllib.parse import urlencode
        qs=urlencode(dict(period=choice,start=start or '',end=end or ''))
        return Response(render_template_string(PAGE,**analytics(start,end),choice=choice,start=start,end=end,qs=qs,refresh='/?'+qs,period_label=f'{start} to {end}' if start else 'All time'),headers={'Cache-Control':'no-store'})
    except ValueError:
        return 'Invalid date range. Return to dashboard and select valid dates.',400
    except (mysql.connector.Error, KeyError):
        app.logger.exception('Dashboard database configuration or query failed')
        return 'Database query failed. Check the VS Code terminal and daily schema upgrade.',503

def report_sections(d):
    return [
        ('Dashboard Overview',['Metric','Value'],d['cards']),
        ('Attraction Popularity',['Attraction','Stamps'],[(p['name'],p['visits']) for p in d['places']]),
        ('Tourism Opportunities',['Attraction','Stamps'],[(p['name'],0) for p in d['opportunities']]),
        ('Journey Completions',['Journey','Completions'],d['journeys']),
        ('Daily Activity',['Date','Stamps'],d['days']),
        ('Monthly Activity',['Month','Stamps'],d['months']),
        ('Reward Performance',['Status','Count'],[('Redeemed',d['reward_used']),('Unredeemed',d['reward_total']-d['reward_used'])]),
        ('Visitor Engagement',['Metric','Value'],[('Active explorers',d['active']),('Stamps per explorer',d['average_stamps']),('Repeat explorers',d['repeat']),('Journey completions',d['completed'])]),
        ('Unique Visitors',['Attraction','Visitors','Stamps'],[(p['name'],p['visitors'],p['visits']) for p in d['places']])]

NOTES = 'Recorded QR activity, not independently verified physical visits. Redemption status is lifetime status of rewards earned in the selected period; unredeemed includes pending vouchers. Repeat explorers visited on multiple UAE calendar days.'
BAR_SECTIONS = {'Attraction Popularity','Journey Completions','Daily Activity','Monthly Activity','Unique Visitors'}

def build_report(fmt,d,label):
    sections=report_sections(d); out=io.BytesIO()
    if fmt=='csv':
        txt=io.StringIO(); w=csv.writer(txt)
        w.writerow(['Period','Generated UAE','Section','Item','Metric','Value'])
        for title,headers,rows in sections:
            for row in rows:
                for i,value in enumerate(row[1:],1):
                    w.writerow([label,d['updated'],title,row[0],headers[i],value])
        w.writerow([label,d['updated'],'Metadata','Definitions','Notes',NOTES])
        out.write(txt.getvalue().encode('utf-8-sig'))
    elif fmt=='xlsx':
        import xlsxwriter
        wb=xlsxwriter.Workbook(out, {'in_memory':True,'strings_to_formulas':False,'strings_to_urls':False})
        heading=wb.add_format({'bold':True,'font_size':18,'font_color':'#123C32'})
        header=wb.add_format({'bold':True,'bg_color':'#123C32','font_color':'white'})
        bands=[wb.add_format({'bg_color':c,'font_color':'#123C32'}) for c in ('#FAF6ED','#EEE8DA')]
        note=wb.add_format({'text_wrap':True,'valign':'top','font_color':'#79694F'})
        sheets={}
        for title,headers,rows in sections:
            ws=wb.add_worksheet(title); sheets[title]=ws
            ws.hide_gridlines(2); ws.set_column('A:A',44); ws.set_column('B:C',24)
            ws.set_column('E:Z',12); ws.set_default_row(18)
            ws.write(0,0,title,heading); ws.write_row(1,0,['Reporting period',label]); ws.write_row(2,0,['Generated UAE',d['updated']]); ws.write_row(3,0,headers,header)
            for i,row in enumerate(rows,4): ws.write_row(i,0,row,bands[i%2])
            ws.freeze_panes(4,0)
            if rows: ws.autofilter(3,0,3+len(rows),len(headers)-1)
            if not rows: ws.write(4,0,'No records in this period')
        def chart_for(title,headers,rows):
            if not rows: return None
            donut=title=='Reward Performance'
            if donut and not d['reward_total']: return None
            if not donut and title not in BAR_SECTIONS: return None
            horizontal=title in ('Attraction Popularity','Journey Completions','Unique Visitors')
            chart=wb.add_chart({'type':'doughnut' if donut else 'bar' if horizontal else 'column'})
            for col in range(1,len(headers)):
                opts={'name':[title,3,col],'categories':[title,4,0,3+len(rows),0],'values':[title,4,col,3+len(rows),col]}
                if donut:
                    opts.update(points=[{'fill':{'color':'#34765A'}},{'fill':{'color':'#E8C583'}}],data_labels={'value':True,'percentage':True,'position':'best_fit','font':{'color':'#123C32'}})
                else:
                    opts.update(fill={'color':['#34765A','#C5A059'][(col-1)%2]},border={'none':True},data_labels={'value':True,'position':'outside_end','font':{'color':'#123C32','size':10}})
                chart.add_series(opts)
            chart.set_title({'name':title}); chart.set_chartarea({'border':{'color':'#D9CEBA'},'fill':{'color':'#FAF6ED'}})
            if donut: chart.set_hole_size(65); chart.set_legend({'position':'bottom'})
            else:
                category={'name':headers[0],'num_font':{'size':10,'color':'#123C32'},'interval_unit':1}
                value={'name':headers[1] if len(headers)==2 else 'Count','min':0,'num_format':'0','major_unit':max(1,(max(max(r[1:]) for r in rows)+7)//8),'max':max(1,max(max(r[1:]) for r in rows)*1.3),'major_gridlines':{'visible':True,'line':{'color':'#DDD5C4'}},'num_font':{'color':'#123C32'}}
                if horizontal: category['reverse']=True; value['crossing']='max'; chart.set_x_axis(value); chart.set_y_axis(category)
                else: chart.set_x_axis(category); chart.set_y_axis(value)
                chart.set_legend({'none':True} if len(headers)==2 else {'position':'bottom'})
            chart.set_size({'width':820,'height':max(350,100+30*len(rows)) if horizontal else 390})
            return chart
        overview=sheets['Dashboard Overview']; overview.merge_range('A18:C22',NOTES,note)
        next_row=3
        for title,headers,rows in sections:
            chart=chart_for(title,headers,rows)
            if chart: sheets[title].insert_chart('E5',chart)
            if title in ('Attraction Popularity','Reward Performance','Monthly Activity','Journey Completions'):
                chart=chart_for(title,headers,rows)
                if chart:
                    overview.insert_chart(next_row,4,chart)
                    next_row+=max(350,100+30*len(rows))//24+4 if title in ('Attraction Popularity','Journey Completions') else 21
        wb.close()
    else:
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, LongTable, TableStyle, KeepTogether
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.graphics.shapes import Drawing, Rect, String, Circle, Wedge
        from xml.sax.saxutils import escape
        green=colors.HexColor('#123c32'); ink=colors.HexColor('#34765a'); gold=colors.HexColor('#e8c583'); cream=colors.HexColor('#faf6ed')
        styles=getSampleStyleSheet(); styles['Title'].textColor=green; styles['Heading2'].textColor=green
        story=[Paragraph('AL MIRFA | Tourism Intelligence',styles['Title']),Paragraph(escape('Reporting period: '+label+' | '+d['updated']),styles['Normal']),Spacer(1,10)]
        for title,headers,rows in sections:
            heading=Paragraph(title,styles['Heading2']); heading.keepWithNext=True; story.append(heading)
            if title=='Reward Performance':
                g=Drawing(480,125); total=d['reward_total']; rate=d['reward_used']/total if total else 0
                g.add(Circle(80,63,50,fillColor=gold if total else colors.lightgrey,strokeColor=None))
                if rate==1: g.add(Circle(80,63,50,fillColor=ink,strokeColor=None))
                elif rate>0: g.add(Wedge(80,63,50,90,90+360*rate,fillColor=ink,strokeColor=None))
                g.add(Circle(80,63,35,fillColor=colors.white,strokeColor=None)); g.add(String(80,59,f'{d["reward_rate"]}%',textAnchor='middle',fontSize=15,fillColor=green)); g.add(String(155,78,f'Redeemed: {d["reward_used"]}',fillColor=ink)); g.add(String(155,56,f'Unredeemed: {total-d["reward_used"]}',fillColor=green)); story.append(g)
            if not rows: story.append(Paragraph('No records in this period.',styles['Normal'])); continue
            # In-table bars preserve all data and paginate with the table.
            visual=title in BAR_SECTIONS and title!='Unique Visitors'
            peak=max([r[1] for r in rows]+[1]) if visual else 1
            body=[]
            for row in rows:
                cells=[Paragraph(escape(str(row[0])),styles['Normal'])]+list(row[1:])
                if visual:
                    g=Drawing(145,10); g.add(Rect(0,2,140,6,fillColor=cream,strokeColor=None)); g.add(Rect(0,2,140*row[1]/peak,6,fillColor=ink,strokeColor=None)); cells.append(g)
                body.append(cells)
            widths=[270,60,150] if visual else ([280,100,100] if len(headers)==3 else [330,150])
            table=LongTable([headers+(['Relative activity'] if visual else [])]+body,repeatRows=1,colWidths=widths)
            table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),green),('TEXTCOLOR',(0,0),(-1,0),colors.white),('ROWBACKGROUNDS',(0,1),(-1,-1),[cream,colors.white]),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)])); story.extend([table,Spacer(1,10)])
        story.append(Paragraph(escape(NOTES),styles['Normal']))
        def footer(c,doc):
            c.setFillColor(green); c.setFont('Helvetica',9); c.drawString(50,30,'AL MIRFA | Tourism Intelligence'); c.drawRightString(A4[0]-50,30,str(doc.page))
        SimpleDocTemplate(out,pagesize=A4,leftMargin=50,rightMargin=50,topMargin=45,bottomMargin=50).build(story,onFirstPage=footer,onLaterPages=footer)
    out.seek(0); return out

@app.get('/export/<fmt>')
def export(fmt):
    if fmt not in ('xlsx','csv','pdf'): return 'Unknown format',404
    try:
        _,start,end=period(); d=analytics(start,end)
    except ValueError: return 'Invalid date range',400
    except (mysql.connector.Error,KeyError): return 'Database query failed',503
    label=f'{start} to {end}' if start else 'All time'
    try: out=build_report(fmt,d,label)
    except ModuleNotFoundError:
        app.logger.exception('Export dependency missing')
        return 'Install export libraries: python -m pip install reportlab openpyxl',503
    response=send_file(out,as_attachment=True,download_name='al-mirfa-full-report.'+fmt,mimetype={'csv':'text/csv','xlsx':'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet','pdf':'application/pdf'}[fmt]); response.headers['Cache-Control']='no-store'; return response

if __name__=='__main__':
    app.run(host='127.0.0.1',port=5001,debug=False)
