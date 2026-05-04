sum=0
n=int(input("Enter the number of numbers"))
print("Enter the numbers")
num=[]
for i in range(n):
    num.append(int(input()))

for i in range(n):
    if num[i]%2==0:
        sum=sum+num[i]
print("sum is :",sum)