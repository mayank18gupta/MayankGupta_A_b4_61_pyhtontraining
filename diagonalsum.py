a=[[1,2,3],
   [4,5,6],
   [6,7,8]]
sum=0
sum2=0
for x in (a):
    for y in  x :
      if a.index(x)==x.index(y):
         sum+=y

for x in (a):
#    for y in x :
        sum += a[len(x)-1][0]
        

   

print(sum) 