# WAP to find the "Prime Factors" of the given number.
def prime_factors(n):
    factor=2
    while n!=1:
        if n%factor==0:
            print(factor,end=" ")
            n=n//factor
        else:
            factor=factor+1

n=int(input("n: "))
prime_factors(n)

