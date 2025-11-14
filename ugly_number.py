# # WAP to check given number is a ugly nuumber or not.
# # if the factors contains only 2,3,5 then it's a ugly number. 
# # "It's a number which includes the prime factors like 2 or 3 or 5 only, if it is getting any another prime factors then it's not a ugly number"
def prime_factors(n):
    factor=2
    # factors=[]
    while n!=1:
        if n%factor==0:
            # factors.append(factor)
            print(factor,end=" ")
            n=n//factor
        else:
            factor=factor+1
    # return factors
print(prime_factors(6))