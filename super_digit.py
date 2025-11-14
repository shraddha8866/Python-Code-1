# find the super digits of a given number. until we get the single digit we need to add the digits. 
n=int(input("n: "))
res=0
while n>0:
    rem=n%10
    res=res+rem
    n=n//10

if(res>9):
    num=res
    new_res=0
    while num>0:
        rem=num%10
        new_res=new_res+rem
        num=num//10
    print(new_res)
else:
    print(res)


