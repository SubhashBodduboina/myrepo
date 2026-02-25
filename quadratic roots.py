a=float(input("enter a first number:"))
b=float(input("enter b first number:"))
c=float(input("enter c first number:"))
d=b**2-4*a*c
if d>0:
    r1=(-b+math.sqrt(d))/(2*a)
    r1=(-b-math.sqrt(d))/(2*a)
    print("roots are real and distint")
    print(f"roots are{r1} and {r2}")
elif d==0:
    r=-/2*a
    print("roots are equal real rotts" ,r1)
else:
    r=b/2*a
    ima=math.sqrt(-d)/2*a
    print("roots are real and imaginary")
    print(f"roots are {r}+{ima}i")
    print(f"roots are and {r}-{ima}i")



