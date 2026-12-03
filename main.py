import json,glob,re,os
W=lambda t:re.findall(r'[^\W_]+',t)
f=sorted(glob.glob('/input/*.in'))[0]
d=json.load(open(f))
n,m,h,s=d['name'],d['mood'],d['history'],d['message']
mw={x.lower() for x in W(s) if len(x)>=3}
nm=[]
for l in h:
 if l.startswith('user: '):
  t=l[6:]
  if any(x.lower() in mw for x in W(t) if len(x)>=3):
   for x in W(t):
    if x[0].isupper() and x!='I' and x not in nm:nm.append(x)
mm=[]
for x in W(s):
 if x[0].isupper() and x!='I' and x not in mm:mm.append(x)
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
r=f"Oh {n}, {M[m]}!"
r+=f" I remember {' and '.join(nm)}." if nm else " I'm here for you."
cl=[l[11:] for l in h if l.startswith('companion: ')]
if cl and [x.lower() for x in W(r)]==[x.lower() for x in W(cl[-1])]:r=r[:-1]+' again.'
o={'reply':r,'remember':[f"mentioned {' and '.join(mm)}"] if mm else []}
os.makedirs('/output',exist_ok=True)
open('/output/'+os.path.basename(f)[:-3]+'.out','w').write(json.dumps(o)+'\n')
