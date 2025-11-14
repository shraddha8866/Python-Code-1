# program to check the given number is a evil number or odius number or not.
# n=15. binary form:1111. no. of one's is 4. so evil number. if we get odd number of one's then it's odius number. 
n=int(input("n: "))
cnt=0
while n!=0:
    if n%2==0:
        n//=2
    else:
        n=n//2
        cnt+=1  
if(cnt%2==0):
    print("Evil")
else:
    print("Odius")


# prpgram to convert values into binary form.
# ??????
n=int(input("n: "))
res=0
temp=1
while n!=0:
    rem=n%2
    res=res+temp*rem
    n=n//2
    temp=temp*10

print(res)
# 1+10*1=11 11+100*1= 111 11+100*0
# res=0, rem=12,res=0+10*0=0,n=6,,,rem=0,res=0+100*0=0,3,res=0+1000*1=1000,1000+1


# Combined Logics. 
n=int(input("n: "))
res=0
temp=1
while n!=0:
    rem=n%2
    res=res+temp*rem
    n=n//2
    temp=temp*10

print(res)
cnt=0
while res!=0:
    rem=res%10
    if rem==1:
        cnt+=1
    res=res//10
if(cnt%2==0):
    print("Evil")
else:
    print("Odius")


# program to shift all odd numbers to the first place and even number to the last place in a given number. 8315682479 97
n=int(input("n: "))
# res=0
# temp=0
# while n!=0:
#     rem=n%10
#     if(rem%2!=0):
#         res=(res+temp*10)+rem
#         n=n/10
#         temp=1
# print(res)

# l1=[]
# l2=[]
# rem=0
# while n!=0:
#     rem=n%10
#     if(rem%2!=0):
#         l1.append(rem)
#     else:
#         l2.append(rem)
#     n=n//10

# print(l1+l2)
        
        
