import os;f,=os.listdir('/input');t=open('/input/'+f).read().split()[1:];o=open('/output/'+f[:-2]+'out','w')
while t:
 r=int(t[0]);w=int(t[1])+1;g='#'.join(t[2:2+r])+'#'*w;t=t[2+r:];v={g.index('S'):0};q=list(v)
 for i in q:
  for j in i-1,i+1,i-w,i+w:
   if g[j]>'#'and j not in v:v[j]=v[i]+1;q+=j,
 print(v.get(g.index('E'),-1),file=o)
