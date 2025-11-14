# WAP to reverse the given number.
n=int(input("n: "))
res=0
while n>0:
    rem=n%10
    res=res*10+rem
    n=n//10

print(res)




