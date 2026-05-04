n=int(input("enter a number"))
order=len(str(n))
sum=0
m=n
while m!=0:
    sum=sum+(m%10)**order
    m=m//10
if sum==n:
    print("is armstrong")
else:
    print("neil armstrong")