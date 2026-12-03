import json,os,re
M='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
n,m,h,g=d['name'],d['mood'],d['history'],d['message']
u=[];c=[]
for x in h:(u,c)[x[0]=='c'].append(x.split(': ',1)[1])
w={x.lower()for x in W(g)if len(x)>2}
b=[l for l in u if any(x.lower()in w for x in W(l))]
r=' '.join(dict.fromkeys(x for l in b for x in N(l)))
p=n+', '+M[M.index(m)+1]+', tell me more.'
if r:p+=' I remember '+r+'.'
if c and W(p.lower())==W(c[-1].lower()):p+=' Again.'
open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':p,'remember':['met '+x for x in dict.fromkeys(N(g))]})+'\n')
