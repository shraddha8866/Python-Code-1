# program to shift all odd numbers to the first place and even number to the last place in a given number. 8315682479 97
# brute-force method
n=int(input("n: "))
odd=0
even=0
while n!=0:
    rem=n%10
    if rem%2==0:
        even=even*10+rem
    else:
        odd=odd*10+rem
    n=n//10

print(odd)
print(even)
# print()concatination??


l1=[]
l2=[]
rem=0
while n!=0:
    rem=n%10
    if(rem%2!=0):
        l1.append(rem)
    else:
        l2.append(rem)
    n=n//10

print(l1+l2)