import os;from bisect import*
f=os.listdir('/input')[0]
*a,=map(int,open('/input/'+f).read().split())
p=1;o=[]
while a[p:]:
 n=a[p];p+=1;d=[]
 for x in a[p:p+n]:d[(b:=bisect_left(d,x)):b+1]=x,
 p+=n;o+=[len(d)]
print(*o,sep='\n',file=open('/output/'+f[:-2]+'out','w'))
