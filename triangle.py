print("Enter the sides of a triangle\n")
a=int(input())
b=int(input())
c=int(input())

if a+b>c and b+c>a and a+c>b:
    side = sorted([a,b,c])
    if side[2]**2==side[1]**2+side[0]**2:
        print("is a right angled triangle\n")
    else:
        print("not a right angle triangle\n")
else:
    print("the given sides does not form a triangle\n")