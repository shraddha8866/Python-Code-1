# WAP to check the given number is a zukerman number of not.
# It's a number which is completely divisible by its product of a given number. 

n=int(input("n: "))
temp=n
prod=1
while n!=0:
    rem=n%10
    if(rem==0):
        prod=0
        break
    prod=prod*rem
    n=n//10

# print(prod)
if(prod!=0):
    if temp%prod==0:
        print("It's a zukerman number")
    else:
        print("It's not a zukerman number")
else:
    print("It's not a zukerman number")

