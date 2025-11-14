#WAP to check the given number is a "armstrong" number or not.
n=int(input("n: "))
temp=n
res=0
while n!=0:
    rem=n%10
    res=res+rem**3
    n=n//10

if(res==temp):
    print("ArmStrong number")
else:
    print("Not a armstrong")

