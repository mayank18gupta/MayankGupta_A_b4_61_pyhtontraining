arr=[1,2,3,4]
arr2=[]
for i in range (0,len(arr)):
 arr2.append(1)
 for j in range (len(arr)):
  if i==j:
     continue 
  else:
    arr2[i]*=arr[j]


print(arr2)