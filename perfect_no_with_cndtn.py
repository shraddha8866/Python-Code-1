# WAP to display the series based on below conditions.
# Try to display all the perfect numbers from 25-90, print the same number if it's a perfect or display the '@'


# def perfect(n):
#     res=0
#     for i in range(1,n):
#         if(n%i==0):
#             res=res+i
#     return res

# start=25
# end=90
# for i in range(start,end+1):
#     if perfect(i)==i:
#         print(i,end=" ")
#     else:
#         print("@",end=" ")

# ext(Fibonacci Series with summation of 3 numbers. )
n=int(input("n: "))
if(n<=0):
    print("Enter a number greater than 0")
else:
    n1=0
    n2=1
    n3=1
    if n==1:
        print(n1,end=" ")
    elif n==2:
        print(n1,end=" ")
        print(n2,end=" ")
    else:
        print(n1,end=" ")
        print(n2,end=" ")
        print(n3,end=" ")
        for i in range(3,n):
            sum=n1+n2+n3
            n1=n2
            n2=n3
            n3=sum
            print(sum,end=" ")
