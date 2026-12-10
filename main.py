from bisect import*;import glob
a=map(int,open(i:=glob.glob('/input/*')[0]).read().split());t=[]
o=open(i.replace('in','out'),'w')
for _ in'*'*next(a):
 for _ in'*'*next(a):j=bisect_left(t,x:=next(a));t[j:j+1]=x,
 print(len(t),file=o);t=[]
