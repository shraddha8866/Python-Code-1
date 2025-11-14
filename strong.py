# WAP to check the given number is a "strong" number or not.
n=int(input("n: "))
temp=n
res=0
while n!=0:
    rem=n%10
    fact=1
    for i in range(1,rem+1):
        fact=fact*i
    res=res+fact
    n=n//10

if(res==temp):
    print("strong number")
else:
    print("not a strong number")