length=int(input("enter the length of array"))
mylist=[]
sum=0

for i in range(0,length):
     a=int(input())
     mylist.append(a)
 
for i in range(0,len(mylist)-1):
      sum+=abs(mylist[i]-mylist[i+1])# abs for absolute and ord for acsii ans map for spae seperated values 

print(sum)

    