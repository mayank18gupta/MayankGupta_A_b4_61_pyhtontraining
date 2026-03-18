def add(a,b):
    print("hello world ")
    sum = a+b 
    mul= a*b
    sub=a-b
    return sum, sub, mul 
a=add(2,2)
print(a)


# return statement
# returns in tuple beacuse tuple is imuutable 

#  types of argument 
# positional argument 
# keyword argumnet 
# default argument 
# vairable length argument /variable numbere of argument 
# 2.
def personalinfo(fname,lname):
    print("First Name=",fname)
    print("Last Name=",lname)


fname="Mayank"
lname='Gupta'

personalinfo(fname,lname)

# default

def city(city="Nagpur"): #default argument
    print(city)
city("Nagpur")
city("mumbai")
city()
# variable length arguments
def studentNames(*name):
    print(name)

studentNames("Mayank","Suresh","Gupta")#tuple

