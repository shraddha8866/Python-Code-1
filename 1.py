# 2 1 4 3 6 5. odd place number+1. Even Place->number -1. 
# n=int(input("n: "))
# for i in range(1,n+1):
#     if(i%2==0):
#         print(i-1,end=" ")
#     else:
#         print(i+1,end=" ")


# ---------------*****-----------
# 1 4 3 8 5 12: odd place same number. Even place-> number*2. 
# for i in range(1,n+1):
#     if(i%2==0):
#         print(i*2,end=" ")
#     else: 
#         print(i,end=" ")


# ---------------*****-----------
# 1 4 27 16 125 : odd place-> cube. Even place->Square. 
# for i in range(1,n+1):
#     if(i%2==0):
#         print(i**2,end=" ")
#     else:
#         print(i**3,end=" ")


# ---------------*****-----------
# val=1
# for i in range(n):
#     print(val,end=" ")
#     val+=3

# ---------------*****-----------
# 5 10 20 40 80
# val=5
# for i in range(n):
#     print(val,end=" ")
#     val*=2

# ---------------*****-----------
# factorial
# or this logic is also fine. 
# val=1
# for i in range(2,n+2):
#     print(val,end=" ")
#     val*=i



# ---------------*****-----------
# using Palindrome logic. 
# def plaindrome(n):
#     res=0
#     while n!=0:
#         rem=n%10
#         res=res*10+rem
#         n=n//10
#     return res
# for i in range(1,n+1):
#     if(plaindrome(i)==i):
#         print(i,end=" ")
    

# binary numbers
# def binary(n):
#     res=0
#     temp=1
#     while n!=0:
#         rem=n%2
#         res=res+temp*rem
#         n=n//2
#         temp=temp*10
#     return res

# for i in range(1,n+1):
#     print(binary(i),end=" ")

# Prime number from 50 to 250.
def prime(n):
    if n>1:
        for i in range(2,n):
            if(n%i==0):
                return False
        else:
            return True
    else:
        return False
    
start=1
end=20
for i in range(start,end):
    if prime(i):
        print(i,end=" ")