# for i in range(1,4):
#     for j in range(1,4):
#         print(i, end=" ")
#     print()
#     # for enter 


n=int(input("entr the number of rows:"))
# for i in range (1,n+1):
#     for j in range(1,n+1):
#          print(chr(64+i), end=" ")
#     print()

# n=int(input("entr the number of rows:"))
# for i in range (1,n+1):
#     for j in range(1,n+1):
#          print(n+1-i, end=" ")# n=5 +1=6-i=1=5,cant do n-- becuse loop wil affect learn n+1-i
#     print()

for i in range (1,n+1):
    for j in range(1,n+2-i):
         print("*", end=" ")
    print()