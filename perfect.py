# WAP to check given number is a "perfect" number or not.
# "perfect" number means sum of all its factor excluding the number itself is equal to the given number. 
n=int(input("n: "))
res=0
for i in range(1,n):
    if(n%i==0):
        res=res+i

if(n==res):
    print("It's a perfect number")
else:
    print("Not a perfect number") #-5,-4, 23,0


# program to print all the perfect numbers in the given range.
start=int(input("start: "))
end=int(input("end: "))

for i in range(start,end+1):
    res=0
    for j in range(1,i):
        if(i%j==0):
            res=res+j
    if(res==i):
        print(i)





