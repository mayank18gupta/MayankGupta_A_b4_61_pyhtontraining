arr=[0,1,0,3,0,2,0,2,0,0]

for i in range(0,len(arr)-1):

    if arr[i]==0:
        for i in range(i,len(arr)-1): 
         temp=arr[i+1]
         arr[i+1]=arr[i]
         arr[i]=temp

print(arr)
        
