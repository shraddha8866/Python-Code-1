# WAP to find sum of a given number
n=int(input("n: "))
res=0
while n!=0:
    rem=n%10 #this logic is used to extract the last digit. 
    res=res+rem
    n=n//10 #this logic is used to eliminate the last digit.

print(f"sum is {res}")




