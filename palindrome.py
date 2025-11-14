# Program to check the given number is palindrome or not. 
n=int(input("n: "))
temp=n
res=0
while n!=0:
    rem=n%10
    res=res*10+rem
    n=n//10

if(temp==res):
    print("Palindrome")
else:
    print("Not a palindrome")

