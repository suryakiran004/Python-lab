n=int(input("Enter a number"))

for i in range(0,n):
    for j in range(1,n+1):
       print(j,end=' ')
    print()
    n=n-1