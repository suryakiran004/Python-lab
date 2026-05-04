n=int(input("Enter a number\n"))
if n<=1:
    print("not a prime\n")
else:
    prime = True
    for i in range(2, (n//2)+1):
        if n%i==0:
            prime = False
            break
    if prime:
        print("is prime")
    else:
        print("not prime")
