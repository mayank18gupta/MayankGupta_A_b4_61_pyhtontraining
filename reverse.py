#reverse a number 
num = 1234567
rev = 0
while (num > 0):
    last = num % 10
    num = num // 10
    rev = rev*10 + last
    print(rev)