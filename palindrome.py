name=input("Enter string to check weather its palindrome")
reverse=""

for i in range(len(name)-1,-1,-1):
      reverse+=name[i]

if name==reverse:
   print("palindrom")
else:
   print('not palindrome')

# reverse logic name[::-1]