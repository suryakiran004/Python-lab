n=int(input("enter a number\n"))
rev=0
while n!=0:
    rev=rev*10+n%10
    n=n//10
print("The reversed num is: ",rev)
    