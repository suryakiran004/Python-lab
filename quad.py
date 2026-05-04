import math
print("Enter the coefficients of the quadratic equation line by line in order\n")
a=int(input())
b=int(input())
c=int(input())

if a==0:
    print("Not a quadratic equation.. root is ",-b/c)
else:
    d=b*b-2*a*b
    if d==0:
        printf("The root is: ",-b/2*a)
    elif d>0:
        print("Roots are real\n")
        print("Root 1: ",-b+d/(2*a))
        print("Root 2: ",-b-d/(2*a))
    else:
        print("Roots are imaginary\n")