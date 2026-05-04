x=int(input("Enter a number\n"))
sum=0
while x!=0:
    sum=sum+(x%10)
    x=x//10
print("The sum is: ",sum)