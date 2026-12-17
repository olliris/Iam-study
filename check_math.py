"""Independent calculations from the cost, reliability and capacity prompts."""
from pathlib import Path
import json,re,math
qs=json.loads(Path(__file__).with_name('iam_study.json').read_text())['questions']
def nums(s):return [float(x) for x in re.findall(r'[0-9]+(?:\.[0-9]+)?',s.replace(',',''))]
def expected(q):
 a,b,c,d=(nums(q['question'])+[0]*4)[:4]
 k=q['id'];m=int(k.split('-')[0][1:]);n=int(k[-3:])
 if m==3:return a+b*c-d
 if m==4:return a*b/100
 if m==5:return a/b if n<25 else round(a/(1+c/100)**b)
 if m==8:return 100*a/(a+b if n<34 else b)
 if m==11:return math.ceil(a/(b*c/100))
 if m==12:return round(a/sum((1+c/100)**(-t) for t in range(1,int(b)+1)))
for q in qs[223:273]:
 v=expected(q)
 hits=[i for i,x in enumerate(q['options']) if nums(x) and abs(nums(x)[0]-v)<.005001 and not x.startswith('-')]
 assert hits==[q["answer"]], (q["id"],v,q["options"],q["answer"])
print('50 calculations')
cases={'M1-D03':40*30+200,'M1-D05':100*(1000-20-30)/1000,'M3-D03':math.floor((110-90)/((8-3)*2))+1,'M3-D04':2+2,'M3-D05':200000*.25,'M3-D06':30/40*100,'M3-D07':1.21/1.1**2,'M4-D01':10*.25,'M5-D02':55/1.1+55/1.1**2-100,'M5-D03':(110-100)*50,'M5-D04':100*80-3000,'M6-D01':90-40,'M6-D03':100-15-8,'M6-D07':8000*.1-500,'M7-D01':3*(12000-8000)-15000,'M7-D04':1000-980,'M8-D02':920/1000*100,'M8-D03':min(24,8,10),'M8-D04':12+4+3-18,'M8-D05':(12/6000)/(15/10000),'M8-D07':round(100*.9**10),'M8-D08':6*1600*.75-7000,'M10-D01':8*12-60,'M10-D02':100*(1-(6/600)/(4/200)),'M11-D01':round(math.sqrt(1400/3),1),'M11-D02':50-(100-60)/2,'M12-D01':60*.6+90*.4-80*.6-40*.4,'M12-D02':120/3-180/5}
vals={'Case-'+k:v for k,v in cases.items()}
for q,v in zip([q for q in qs if q['id'].startswith('Field-') and q['id'].endswith('-2')],[96+94-98,None,(26-6)/5,2*(6//3),40-38-36+35,None,8*.30,None,30+45-60,8*3+6-(19+14-5),30+max(70,90)+20,121/1.1**2,32+18-9-3,None,50/60*100,None,31-24,20/3,40/70*100],strict=True):
 if v!=None:vals[q['id']]=v
for k,z in vals.items():
 q=next(q for q in qs if q['id']==k)
 s=q['options'][q['answer']].replace('−','-').replace(',','')
 assert abs(float(re.search(r'-?[0-9]+(?:\.[0-9]+)?',s)[0])-z)<.00501,(k,s,z)
print(len(vals),'additional numeric answer checks')
transfer=[30-4-14-5-3,100*(1-.95*(1-.2**2)),32-18+4,round(6000*1.1**-1+6000*1.1**-2-10000),58-12-42,2*(85-75),100-62-8*5-3+9,9*5000/(15*2000),240-18-15+6,(90-30)/10-4]
assert round(sum(4000*1.1**-t for t in (1,2,3))-10000,2)==-52.59
assert abs((1-.98*.99)-.0298)<1e-10
assert 24-19-2==3 and 30-12+5==23 and 55-10-8<39
assert 130-120==10 and 65+24+2-4==87 and 8*6000/(2000*12)==2
assert 24+16-7==33 and (48-12)/6-4==2
for q,val in zip([q for q in qs if q['id'].startswith('Transfer-')],transfer,strict=True):
 hits=[j for j,o in enumerate(q['options']) if abs(val-nums(o)[0]*(-1 if o.startswith('−') else 1))<.00001]
 assert hits==[q['answer']],(q['id'],val,hits)
print('10 transfer questions + case checkpoints OK')

# Additional guided lessons, illustrative assumptions only
assert (10-2,3*24-16,36+28-56,12-8-2-1)==(8,56,8,1)
assert math.isclose(.02*.10*.20,.0004)
assert 110000-4*(110000-10000)/10==70000
assert (6*4,15+3*4,6*8,15+3*8)==(24,27,48,39)
assert math.isclose((121-24.2)/1.1**2,80)
assert round(133.10/1.1**2-100)==10
assert 120*55-100*50==20*50+120*5==1600
assert (980/4,20/4,980/1000,(20-12)/4)==(245,5,.98,2)
assert (12-8)*2/(8-6)==4 and 80+25-15+5==95
assert round(210/(1/1.1+1/1.21),2)==121
assert round(115/1.1+140/1.21,2)==220.25
assert [(round(40+50*w),round(80-10*w)) for w in [.6,.8]]==[(70,74),(80,72)]
print('Guided IAM examples OK')

# Additional book exercises
assert 2+4+1+2+5+1==15 and 2+4+5+1==12 and 2+max(4,5)+1==8
assert ((10-4)*2+(10-8)*3)/(13-10)==6
assert 60+5+5*8+3==108 and 108-6==102
print('Book exercises, outage, recovery and TOTEX OK')

from fractions import Fraction
assert 96+94-(100-2)==92
assert Fraction(108,120)==Fraction(9,10)
assert round(10800/116,2)==93.10 and round(11200/120,2)==93.33
assert 120*95//100==114>112
print("1.01 · coverage and missing data bounds OK")
