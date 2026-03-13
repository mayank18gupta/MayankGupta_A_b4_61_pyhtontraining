n1=input("enter 1st string ").strip()
n2=input("enter 2nd string").strip()
c1=0
c2=1

if len(n1)==len(n2):
    c1=1

for i in n1:
    if i in n2:
        continue
    else:
        c2=0

if c1==1 and c2==1 :
    print("anagram")
else:
    print("not anagram")
