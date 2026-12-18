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


# IAM modules 1 and 2 • independent checks using annuity and direct costing
from decimal import Decimal as _ia1D
_ia1r = _ia1D('0.05')
_ia1pv = (1 - (1 + _ia1r)**-5) / _ia1r
assert round(3000 * _ia1pv - 12000, 2) == _ia1D('988.43')
assert round(12000 - 3000 * _ia1pv + 1200 / (1 + _ia1r)**2, 2) == _ia1D('100.01')
assert 40000 + 8000 * 5 - (52000 + 5000 * 5) == 3000
assert 20000 + 4000 * 5 - (28000 + 2000 * 5) == 2000
assert (100 - 80) * 30 + 200 == 800
assert 42 - (5 * 5 + 3 * 5) == 2 and 42 - (5 * 5 + 2 * 5 + 4) == 3
assert (1000 - 10 - 50) * 100 // 1000 == 94 and (1000 - 10) * 100 // 1000 == 99
assert 60 / 10 == 6 and 60 - min(8,5) * 10 == 10
assert 1000000 / 100 == 20000 / 2 == 10000
assert 480 * 100 / 500 == 96 and 60 + 28 - 15 == 73 and 73 - 60 == 13
assert 90 * 120 / 100 - 100 * 90 / 100 == 18 and 108 - 100 == 8
assert 2 * (45000 + 600 * 12) == 104400
assert 104400 + 30000 + 4000 + 6000 == 144400
assert 40000 + 3 * 2 * 600 == 43600
assert 36 + 28 - (3 * 24 - 16) == 8 and 3 * 40 - 100 == 20
assert 240 + 120 + 100 - 400 == 60 and 400 - 240 == 160
assert 8 * 3 == 24 and 2 * 16 - 24 == 8
print('IAM 1.02–2.05 investment, capacity, service and resource cases OK')



def verify_iam_m345():
    assert 6000-2500*2==1000 and 6000-2500*3==-1500
    assert (72-24*2)/2==12
    assert (90*6+60*4,75*6+90*4)==(780,810)
    assert (5+1+5+2,5+1+1+2)==(13,9)
    assert (11000-600)-(12000-2400)==800
    assert 70+18-80==8 and 80-(70-10+18)==2
    assert (60*50+1000)/20*90+30*2*50==21000
    assert round(2/10-1/20,3)==.15
    assert sum([10,15,35,25,10])==95 and 95-10==85
    assert 6/30==.2 and 26+2-(30-4-2)==4 and 28+2-(30-4-2+3)==3
    assert [round(sum(5000*1.1**(-x) for x in (1,2))+v*1.1**(-3)-10000,2) for v in (0,3000,1500)]==[-1322.31,931.63,-195.34]
    assert round(7000*(1-1.05**(-3))/.05-20000,2)==-937.26
    assert 8600-(2000+75*80)==600 and 8600+25*90-10000==850
verify_iam_m345()



def verify_iam_m67():
    from math import ceil, isclose
    assert 90-40==50 and 90+8-55==43 and 90+8-40==58
    a=.02+.98*.1**2
    assert isclose(a,.0298) and isclose(a*.2,.00596) and isclose(.02+.98*.1**2*.2,.02196)
    assert 100-8-20==72 and round(7200/92,2)==78.26 and 92-78==14
    factor=(1-1.10**(-3))/.10
    assert round(factor,6)==2.486852 and round((10000/factor+8000)/60,2)==200.35
    assert round(factor*(180*60-8000),2)==6963.19
    assert [next(m for m in range(50) if 100+g*m>cap)-4 for cap,g in [(140,5),(130,5),(130,2)]]==[5,3,12]
    assert [(90-50*w,80-10*w) for w in [.2,.25,.3]]==[(80,78),(77.5,77.5),(75,77)]
    assert [18-x-y for x,y in [(12,7),(8,7),(8,11)]]==[-1,3,-1]
    assert 20+90==110 and 48+90==138 and 115-110==5 and 138-115==23
    assert 30+4*(12-10)==38 and ceil(38/(10+5-12))==13
    assert 198/200==.99 and round(18800/198,2)==94.95 and 188/200==.94
    assert 300/400==.75 and 26400/300==88 and 26400/400==66
    assert 20/10==(36-12)/12==2 and round((36-8)/12,2)==2.33
verify_iam_m67()



# IAM study cases, topics 8.01–12.02. Independent reconstruction of the numerical examples.
from fractions import Fraction as F
assert min(n for n in range(1,51) if F(12,n)+F(2,5)<1)==21
assert (12*50+1500*F(2,5),1500-1200)==(1200,300)
assert [12-sum([4,1,travel,2]) for travel in (6,2)]==[-1,3]
assert min(36,32,30)==30
queue=0
for capacity in [24]*5+[30]*10:
 queue+=28-capacity
assert queue==0 and 5*(28-24)==20
assert 24000+2*18000==60000 and 65000-12000==53000 and 65000-60000==5000
assert F(8,6000)/F(6,3000)==F(2,3) and [F(t*1000,h)for t,h in [(12,3000),(36,6000)]]==[4,6]
assert F(6,60)/F(3,150)==5 and [F(n*100,t)for n,t in [(12,300),(5,100)]]==[4,5]
assert 18*2+6==42 and 24+20==44 and 12-8==4
assert 6-4==2 and (4-1)*100/4==75
demand=[80,90,100,110,120]
for end in (1,2):
 actual=demand[end+2]
 assert actual-sum(demand[end-1:end+1])/2==25
 assert actual==demand[end]+2*(demand[end]-demand[end-1])
assert 120*50==6000 and (120-20)*F(13,10)*50==6500
for prob in (F(3,5),F(7,12)):
 gain=prob*80+(1-prob)*(-40)
 delay=prob*60-5
 assert (gain,delay)==((32,31) if prob==F(3,5) else (30,30))
for weights,expected in [([5,3,2],[76,71]),([4,4,2],[72,74])]:
 assert [sum(a*b for a,b in zip(weights,scores))/10 for scores in [[90,50,80],[60,90,70]]]==expected
totals=[]
for rate in (2*60+30,180):
 annual=1000+10*rate
 totals.append(sum(F(20,21)**t*cash for t,cash in enumerate([10500,annual,annual-500])))
assert [round(x*100) for x in totals+[totals[1]-totals[0]]]==[1469501,1525283,55782]
print('IAM 8–12 numerical study checks passed')


assert 120/3-180/5==4
assert round(120/sum(1.05**(-t)for t in range(1,4)),2)==44.07
assert round(180/sum(1.05**(-t)for t in range(1,6)),2)==41.58
assert 3-1-2-1==-1 and 7-2-(8-6)==3 and 90-4+9==95
from fractions import Fraction
x=Fraction(20,21)
a,b=10500+2500*x+2000*x*x,10500+2800*x+3200*x*x
assert round((4*a+b)/5*100)==1496984 and round(1000*(15000-a)/(b-a))==222

def verify_m1_applications():
    from fractions import Fraction as F
    assert (100-60)*30+200==1400
    assert 100*(1000-30-20)/1000==95
    assert [n for n in range(10) if n*9==26-6+n*4]==[4]
    shifts=[8,8,6,6]
    assert sum(shifts)//6==4 and min(shifts)>=2*3
    assert 40-(38+36-35)==1
    assert F(8,100)*F(30,100)==F(24,1000)
verify_m1_applications()


def _iam_module2_questions():
    # M2-Q015: monthly versus quarterly performance
    from fractions import Fraction
    readiness=[93,96,98]
    assert sum(v<95 for v in readiness)==1 and round(sum(readiness)/3,2)==95.67
    # Case-M2-D04: annual totals before checking access
    assert (3*40-100,130-3*40)==(20,10) and Fraction(130-100,100)==Fraction(3,10)
    # Case-M2-D05: exposure-specific rate change
    old,new=[Fraction(8*1000,h) for h in (1000,2000)]
    assert (old,new)==(8,4) and (old-new)/old==Fraction(1,2)
    # Field-M2-D04-2: find the first feasible whole hour of transfer
    feasible=[h for h in range(76) if 30+45-h<=60 and 20+h<=60]
    assert min(feasible)==15 and max(feasible)==40 and 120-(30+45+20)==25
_iam_module2_questions()
print('IAM module 2 reviewed questions · monthly thresholds, capacity and rate comparisons OK')


def verify_iam3_bank():
    from decimal import Decimal as D
    for buy,annual,years,resale,key in [(24000,3000,6,4000,38000),(35000,6000,5,5000,60000),(18000,4500,4,2000,34000),(60000,8000,7,10000,106000),(12000,2000,3,1500,16500),(45000,7000,8,6000,95000)]:
        assert sum([buy]+[annual]*years+[-resale])==key
    assert (6*2+4,30+30)==(16,60)
    assert (D(1100)-D(550))/D('1.10')==500
    assert [110+3*2*i-(90+8*2*i) for i in range(4)]==[20,10,0,-10]
    assert 90+8*2*2==122 and 2+2-3==1
    assert (200000//4,60000-200000//4)==(50000,10000)
    assert [round(100*x/y,1) for x,y in [(30,40),(36,40),(30,35),(30,48)]]==[75,90,85.7,62.5]
    assert D('1.21')/D('1.10')**2==1
    assert 8*3+6-(19+14-5)==2
    assert round(10000+2000/1.05+1000/1.05**2)==12812
verify_iam3_bank()


def _iam45_arithmetic():
    from fractions import Fraction as F
    from math import isclose
    losses=[(100000,5),(80000,10),(40000,20),(250000,4),(60000,15),(50000,8)]
    assert [F(a*p,100)for a,p in losses]==[5000,8000,8000,10000,9000,4000]
    periods=[(30,8),(50,12),(16,6),(40,10),(90,25),(25,7)]
    assert [round(100*F(a,b))for a,b in periods]==[375,417,267,400,360,357]
    receipts=[(11000,1,10),(15000,2,5),(20000,3,4),(12000,4,6),(18000,2,8),(5000,5,3)]
    assert [round(a*F(100,100+r)**n)for a,n,r in receipts]==[10000,13605,17780,9505,15432,4313]
    assert 12000-5000-4000==3000 and 33000*F(100,110)-30000==0
    assert 150*(60-50)==1500 and 150*60-200*50==-1000
    assert F(10,100)*F(25,100)==F(25,1000)
    assert round(100*(55*F(10,11)+55*F(10,11)**2-100))==-455
    assert (110-100)*50==500 and 110*55-100*50==1050 and 110*(55-50)==550
    assert 100*80-3000==5000 and 30+max(70,90)+20==140 and 121*F(10,11)**2==100
_iam45_arithmetic()
print('IAM modules 4 and 5 question checks passed')


def _check_m11_m12():
    from math import ceil,sqrt
    assert (80+100+120)/3==100 and 50*.90==45
    assert [ceil(d/(r*p/100))for d,r,p in [(1400,600,80),(1200,400,90),(2500,1000,85),(400,250,80),(3200,800,90),(1100,500,95)]]==[3,4,3,2,5,3]
    assert round(sqrt((10**2+20**2+30**2)/3),1)==21.6 and round(20/3,2)==6.67
    assert 100/2-max(0,(100-60)/2)==30
    assert 1050/1.05==1000 and 3*70+40==250 and 21000/3==7000
    assert [round(c/sum((1+r/100)**(-t)for t in range(1,n+1)))for c,n,r in [(60000,5,5),(80000,8,5),(40000,4,4),(100000,10,6),(35000,6,3),(75000,7,7)]]==[13858,12378,11020,13587,6461,13916]
    assert .6*(60-80)+.4*(90-40)==8 and round(100*40/70,2)==57.14
_check_m11_m12()


def _module6_decision_checks():
    from fractions import Fraction as F
    from itertools import combinations
    assert 90-50==40 and 100-8-15==77
    assert 3*(120-70-30)==60
    # Positive discount factors strictly reduce each of the three receipts.
    for rate in [F(1,1000),F(5,100),F(2,1)]:
        assert sum(20/(1+rate)**t for t in (1,2,3)) < 60
    costs={'A':6,'B':5,'C':5}
    assert [p for n in range(1,4) for p in combinations(costs,n) if 'A' in p and sum(costs[x]for x in p)<=10]==[('A',)]
    assert 8000*F(1,10)-500==300
    assert 32+18-9-3==38 and 30-(4+14+5)-3==4
    assert F(5,100)+F(95,100)*F(20,100)**2==F(88,1000)
    assert 32-(18-4)==18<2000*F(1,100)
    cash=100*80-2000
    assert [round(sum(value*F(10,11)**t for t in [1,2])-10000)for value in (cash,8000,22000)]==[413,3884,28182]
    assert 30+50<=80<60+30 and 58-12-42==4
    assert (75+5*2)*2-75*2==20
    assert 100-(62+8*5+3-9)==4
    assert F(9,2000)/F(15,5000)==F(3,2)
    assert 240-(18+15-6)==213 and (90-30)/10-(3+1)==2
_module6_decision_checks()
print('IAM module 6 decision cases, thresholds and risk calculations OK')


# IAM modules 7 and 8. Independent cross-checks for each worked result.
def check_iam_m78_calculations():
    from fractions import Fraction
    assert Fraction(100,125)==Fraction(80,100)
    assert 95-50==45 and round(50/95*100,2)==52.63
    assert 970/1000==.97 and round(900/970*100,2)==92.78
    assert (2+4+5+9)/4==5
    for (u,r),ans in zip([(120,8),(80,20),(200,10),(250,25),(90,10),(60,15),(400,20),(150,5)],[93.75,80,95.24,90.91,90,80,95.24,96.77],strict=True):
        assert round(100/(1+r/u),2)==ans
    for (a,b),ans in zip([(108,120),(60,75),(186,200),(225,250),(72,90),(152,160)],[90,80,93,90,80,95],strict=True):
        assert 100*(b-a)/b==100-ans
    assert 2*60-100==20 and 900/(900+30+70)==.90
    assert 3*(12000-8000)-15000==-3000 and 1000-980==20
    assert 12000/4000==3 and 15000/6000==2.5 and 12<=13<15
    assert (900+20)/1000==.92 and min(24,8,10)==8
    assert 3+12+4-18==1 and round(12*10000/(15*6000),2)==1.33
    assert round(100*.90**10)==35 and 6*1600*.75-7000==200
    assert round(5000/(50+2+8),2)==83.33
check_iam_m78_calculations()


def _check_m9_m10():
    from fractions import Fraction
    assert 60/12==5 and 8*12-60==36
    before, after=Fraction(4,200),Fraction(6,600)
    assert (before-after)/before==Fraction(1,2)
    assert min(40,31)-24==7 and 40-31==9 and 40-24==16
    assert 2*Fraction(1,4)==Fraction(1,2)
_check_m9_m10()

