a=float(input("Enter the First Number : "))
b=float(input("Enter the Second Number : "))
Operater=input(" Enter Operater (+,-,*,/,%,**): ")
if Operater == ("+"):
    print(a+b)
elif Operater == ("-"):
    print(a-b)
elif Operater == ("*"):
    print(a*b)
elif Operater == ("/"):
    print(a/b)
elif Operater ==("%"):
    print(a%b)
elif Operater == ("**"):
    print(a**b)
else:
    print("invalid Operater")
