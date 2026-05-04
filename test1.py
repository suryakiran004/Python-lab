s=input("Enter a string")
ss=input("Enter substring")
ls=len(s)
lss=len(ss)
ns=""
i=0
while i<ls:
    css=s[i:i+lss:1]
    if css==ss:
        i=i+lss
    else:
        ns=ns+s[i]
        i+=1
print(ns)