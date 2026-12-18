"""Regenerate figures.js (IAM pedagogical SVG figures) from lesson text and worked examples: python figures_build.py"""
import json, pathlib
F={}
def T(x,y,s,cls='vz-t',anchor='middle',size=13,weight=None):
    w=f' font-weight="{weight}"' if weight else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" class="{cls}" font-size="{size}"{w}>{s}</text>'
def box(x,y,w,h,cls='vz-box',r=10):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="{cls}"/>'
def arrow(x1,y1,x2,y2,cls='vz-line'):
    import math
    a=math.atan2(y2-y1,x2-x1);l=8
    p1=(x2-l*math.cos(a-0.45),y2-l*math.sin(a-0.45));p2=(x2-l*math.cos(a+0.45),y2-l*math.sin(a+0.45))
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"/><path d="M{x2} {y2} L{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} Z" class="vz-head"/>'
def fig(lid,title,caption,w,h,body,alt):
    F[lid]={'title':title,'caption':caption,'svg':f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{alt}">{body}</svg>'}

# M1-L01 line of sight
steps=['Organizational objectives','Asset management policy','SAMP and AM objectives','Asset management plans','Funded work and activities']
b=''
for i,s in enumerate(steps):
    y=10+i*56
    b+=box(150,y,300,40,'vz-boxa' if i==2 else 'vz-box')+T(300,y+25,s,'vz-t',size=14,weight=600)
    if i<4:b+=arrow(300,y+40,300,y+56)
b+=f'<path d="M450 266 C540 266 540 30 450 30" class="vz-ref" fill="none"/>'+arrow(462,30,452,30,'vz-ref')
b+=T(548,150,'Operational','vz-m','start',12)+T(548,166,'evidence','vz-m','start',12)+T(548,182,'fed back up','vz-m','start',12)
b+=T(30,150,'Each task','vz-m','start',12)+T(30,166,'traces back','vz-m','start',12)+T(30,182,'to an outcome','vz-m','start',12)
fig('M1-L01','Line of sight','Strategic outcomes cascade into policy, SAMP, measurable objectives, AMPs and funded work. Evidence from operations flows back to management. Alignment is also horizontal across finance, engineering, operations and safety.',640,290,b,'Cascade from organizational objectives to funded work with feedback loop')

# M1-L07 lifecycle stages
st=['Need definition','Concept','Design','Acquisition','Installation','Commissioning','Operation','Maintenance','Renewal','Retirement']
b=''
for i,s in enumerate(st):
    r,c=divmod(i,5);x=8+c*128;y=14+r*92
    if r==1:x=8+(4-c)*128
    b+=box(x,y,116,46,'vz-boxa' if i<3 else 'vz-box')+T(x+58,y+28,s,'vz-t',size=12.5,weight=600)
    if i in (0,1,2,3):b+=arrow(x+116,y+23,x+128,y+23)
    if i==4:b+=arrow(x+58,y+46,x+58,y+92)
    if i in (5,6,7,8):b+=arrow(x,y+23,x-12,y+23)
b+=T(8,176,'Shaded: early decisions that most influence later cost, safety, maintainability and obsolescence.','vz-m','start',12)
fig('M1-L07','Asset life cycle stages','Stage gates verify evidence before resources are committed. Before buying new, compare alternatives such as life extension, sharing capacity or demand management.',648,190,b,'Ten life cycle stages from need definition to retirement')

# M1-L03 management system elements as PDCA
els=[('Context','Plan'),('Leadership','Plan'),('Planning','Plan'),('Support','Do'),('Operation','Do'),('Performance evaluation','Check'),('Improvement','Act')]
b=''
cols={'Plan':0,'Do':1,'Check':2,'Act':3}
counts={k:0 for k in cols}
for k,x in cols.items():b+=T(80+x*160,20,k,'vz-a',size=14,weight=700)
for e,k in els:
    c=cols[k];y=34+counts[k]*48;counts[k]+=1
    b+=box(10+c*160,y,140,38)+T(80+c*160,y+24,e,'vz-t',size=12.5,weight=600)
for c in range(3):b+=arrow(150+c*160,53,170+c*160,53)
b+=f'<path d="M570 72 C 600 200, 40 200, 60 182" class="vz-ref" fill="none"/>'+T(320,196,'continual improvement loop','vz-m',size=12)
fig('M1-L03','The asset management system','Elements of a management system as listed in the lesson, grouped by plan–do–check–act. ISO 55000 gives terms and principles, ISO 55001 the requirements, ISO 55002 guidance. A conformity certificate does not prove every asset is safe or every investment optimal.',650,206,b,'Seven management system elements grouped by plan, do, check and act')

# M2-L03 SAMP inputs/outputs
ins=['Asset condition (current and forecast)','Demand','Capability and resources','Risks and constraints']
outs=['Service targets','Priorities and decision criteria','Capabilities','Long-term investment needs']
b=T(110,16,'Assess','vz-m',size=12,weight=700)+T(530,16,'Define','vz-m',size=12,weight=700)
for i,s in enumerate(ins):
    y=26+i*46;b+=box(0,y,220,36)+T(110,y+22,s,'vz-t',size=12)+arrow(220,y+18,262,128)
b+=box(262,98,116,60,'vz-boxa')+T(320,124,'SAMP','vz-a',size=18,weight=700)+T(320,144,'traceable to strategy','vz-m',size=11)
for i,s in enumerate(outs):
    y=26+i*46;b+=box(420,y,220,36)+T(530,y+22,s,'vz-t',size=12)+arrow(378,128,420,y+18)
fig('M2-L03','What the SAMP connects','The SAMP explains how organizational objectives become asset management objectives and the approach for achieving them, aligned across asset portfolios.',640,214,b,'SAMP between assessed inputs and defined outputs')

# M1-L10 governance and maturity gap
b=box(0,10,300,90,'vz-boxa')+T(150,42,'Governance','vz-a',size=15,weight=700)+T(150,64,'sets accountability and oversight','vz-t',size=12)+T(150,82,'assigns decision rights','vz-m',size=12)
b+=box(340,10,300,90)+T(490,42,'Management','vz-t',size=15,weight=700)+T(490,64,'executes within that framework','vz-t',size=12)+T(490,82,'reports performance','vz-m',size=12)
b+=arrow(300,40,340,40)+arrow(340,72,300,72,'vz-ref')
y0=150;b+=T(0,y0-14,'Maturity assessment','vz-t','start',13,700)
b+=f'<rect x="0" y="{y0}" width="640" height="16" rx="8" class="vz-wait"/><rect x="0" y="{y0}" width="250" height="16" rx="8" class="vz-fill"/>'
b+=f'<line x1="470" y1="{y0-6}" x2="470" y2="{y0+22}" class="vz-limit"/>'+T(250,y0+38,'Current capability','vz-a',size=12,weight=700)+T(470,y0+38,'Desired capability','vz-t',size=12,weight=700)
b+=arrow(258,y0+8,462,y0+8,'vz-ref')+T(360,y0-6,'gap · prioritise by value','vz-m',size=11)
fig('M1-L10','Governance and maturity','Governance sets accountability and oversight; management executes. Maturity assessment compares current with desired capability and prioritises improvements by value rather than chasing a score.',640,200,b,'Governance and management boxes with a capability gap bar')

# M4-L01 risk process
st=['Scope, context and criteria','Identify causes, events, consequences','Analyze likelihood, impact, uncertainty','Evaluate against criteria','Treat · owners, deadlines, residual risk']
b=''
for i,s in enumerate(st):
    y=8+i*50;words=s.split(' ');mid=len(words)//2+1
    b+=box(90,y,400,40,'vz-boxa' if i==4 else 'vz-box')+T(290,y+25,s,'vz-t',size=12.5,weight=600)
    if i<4:b+=arrow(290,y+40,290,y+50)
b+=box(0,8,70,240,'vz-wait')+T(35,120,'Communicate','vz-m',size=11,weight=700)+T(35,136,'and consult','vz-m',size=11)
b+=box(510,8,90,240,'vz-wait')+T(555,120,'Monitor,','vz-m',size=11,weight=700)+T(555,136,'review and','vz-m',size=11)+T(555,152,'report','vz-m',size=11)
fig('M4-L01','Risk management process','The steps in the lesson, integrated with enterprise risk management rather than an isolated register. ISO 31000 is guidance, not a certifiable management system.',600,256,b,'Five-step risk process with communication and monitoring alongside')

# M3-L07 CAPEX OPEX TOTEX whole-life cost (lesson example)
sx=lambda v:40+v/40000*540
b=f'<rect x="{sx(0)}" y="30" width="{sx(20000)-sx(0):.1f}" height="44" rx="6" class="vz-fill"/>'
for k in range(5):b+=f'<rect x="{sx(20000+4000*k)+1:.1f}" y="30" width="{sx(4000)-sx(0)-2:.1f}" height="44" rx="4" class="vz-band2b"/>'
b+=T((sx(0)+sx(20000))/2,57,'Acquisition 20,000','vz-on',size=13,weight=700)
for k in range(5):b+=T(sx(22000+4000*k),57,f'Y{k+1}','vz-t',size=11,weight=600)
b+=f'<line x1="{sx(0)}" y1="90" x2="{sx(40000)}" y2="90" class="vz-axis"/>'
for v in (0,10000,20000,30000,40000):b+=f'<line x1="{sx(v):.1f}" y1="90" x2="{sx(v):.1f}" y2="95" class="vz-axis"/>'+T(sx(v),110,f'{v:,}','vz-m',size=11)
b+=T(sx(10000),20,'CAPEX (if capitalised)','vz-a',size=12,weight=700)+T(sx(30000),20,'OPEX · 4,000 a year × 5','vz-t',size=12,weight=700)
b+=f'<line x1="{sx(0)}" y1="128" x2="{sx(40000)}" y2="128" class="vz-line"/>'+T(sx(20000),148,'TOTEX · 40,000 undiscounted, before disposal or salvage','vz-t',size=13,weight=700)
fig('M3-L07','CAPEX, OPEX and TOTEX in a whole-life cost','Lesson example: 20,000 now and 4,000 a year for five years. TOTEX brings capital and operating expenditure into one decision. Capitalisation depends on accounting policy; discount future cash flows before comparing options.',620,160,b,'Bar of 20,000 acquisition plus five annual 4,000 costs, totalling 40,000')

# M5-L02 payback cumulative cash
vals=[-50000+15000*k for k in range(5)]
sx=lambda t:60+t/4*520;sy=lambda v:120-(v/50000)*90
b=f'<line x1="60" y1="{sy(0)}" x2="590" y2="{sy(0)}" class="vz-axis"/>'
for k in range(5):b+=T(sx(k),232,f'Year {k}','vz-m',size=11)
b+='<polyline points="'+' '.join(f'{sx(k):.1f},{sy(v):.1f}' for k,v in enumerate(vals))+'" class="vz-curve"/>'
for k,v in enumerate(vals):b+=f'<circle cx="{sx(k):.1f}" cy="{sy(v):.1f}" r="5" class="vz-dot"/>'+T(sx(k),sy(v)+(18 if v<0 else -10),f'{v:,}','vz-t',size=11,weight=600)
pb=50000/15000
b+=f'<line x1="{sx(pb):.1f}" y1="30" x2="{sx(pb):.1f}" y2="{sy(0)+10}" class="vz-ref"/>'+T(sx(pb),24,'Simple payback 3.33 years','vz-a',size=12,weight=700)
b+=T(54,sy(0)+4,'0','vz-m','end',11)
fig('M5-L02','Simple payback from cumulative cash flow','Lesson example: a 50,000 replacement saves 15,000 a year for four years. Cumulative cash turns positive after 3.33 years. Payback ignores later returns and, when simple, the time value of money; NPV depends on the discount rate.',620,244,b,'Cumulative cash flow from minus 50,000 crossing zero at 3.33 years')

pathlib.Path(__file__).with_name('figures.js').write_text('/* Pedagogical figures generated by figures_build.py from lesson content. */\nwindow.LSS_FIGURES='+json.dumps(F,ensure_ascii=False)+';\n',encoding='utf8')
print(list(F))
