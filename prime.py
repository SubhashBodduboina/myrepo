def is_prime(n):
    if n >=1:
        for i in range(2,n):
            if n%i==0:
                return "not prime"
            return "prime"
    return "not prime"
number=int(input("enter a number :"))
print(is_prime(number))