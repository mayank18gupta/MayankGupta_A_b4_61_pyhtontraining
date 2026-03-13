name ="mayank"
newname=""
reverse=""

for i in name :
    if i not in newname:
        newname+=i
print(name)
print(newname)

for i in range(len(name)-1,-1,-1):
        
        reverse+= name[i]

print(reverse)        