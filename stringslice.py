name="Mayankgupta"
print(name[0])
print(name[-1])
print(name[0:5])
print(name[::-1])     #Ccan give array index out of bound if the number is bigger 
print(name[1:])
print(name[1:8:2])

s="my name is mayank surresh gupta"
print(s.find("mayank"))   #11
print(s.find("python"))   #-1
print(s.find("gupta"))    #26


s="prashant","ashish","sandip"
m="|".join(s)
print(m)

# upper 
# loer 
# capitalise 
# title 
# swapcase 

# print('subject masrks:')
# phy=50
# chem=60
# math=70
# print("physics={} chemistry={} math={}". format(phy,chem,math))
# print("physics={0} chemistry={1} math={2}". format(phy,chem,math))
# print("physics={x} chemistry={y} math={z}". format(x=phy,y=chem,z=math))
# total=phy+chem+math
# print("total marks",f"{total}")
# print("roll no=","7".zfill(4))


print('prashantjha777'.isalnum())

#True

print('prashantjha'.isalpha()) #True

print('777f'.isdigit())

print('sdsdsdsd'.islower())

print(''.islower())

print('PRASHANTj'.isupper())

print('My Name Is Prashant'.istitle())

print(''.istitle())

print(''.isspace())

print("Hello".startswith("He"))

print("Hello".endswith("lo"))