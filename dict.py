dict = {1:"Mayank",2:"Gupta ","rollno":61}

print(dict)
print(type(dict))#type return datatype class ,id for address 
# print(dict(1)) dosent work 

dict2 ={
    101:"Mayank",
    102:"ashish",
    "103":"mohini",
    "104":"gupta",
    101:"ashish",
    104:"ashis"


}
# update same keys of same datatype  
print(dict2)
a=dict2[102]
print(a)

dict2[102]="peter"
print(dict2)


for x in dict2 :
    print(x)
    # x points to the keys of dictionary 

for x in dict2.values():
        print(x)
# x points to valuues by values 

for x ,y in dict2.items():
      print(x,y)
    #   items print both values and keys but uses two variable 

dict2["mobile.no"]=49773420979
print(dict2)
# add key and a value  pair 

dict2.pop(101)
print(dict2)
# pop items 