# WAP to check given number is a disorium number or not. 

# num=int(input("num: "))
# len=0
# temp1=num
# temp2=num
# # To get the length of the number
# while num!=0:
#     len+=1
#     num=num//10
# # print(len)

# res=0
# while temp1!=0:
#     rem=temp1%10
#     res=res+rem**len
#     len-=1
#     temp1=temp1//10

# if(temp2==res):
#     print("It's a disarium number")
# else:
#     print("Not a disarium number")


# # WAP to display the frequency of each number from the given number.

num=8266621884355524111376881
temp1=num
len=0
while temp1!=0:
    len+=1
    temp1=temp1//10

while (len>0):
    cnt=0
    rem=0
    while num!=0:
        
        rem=rem%10
        num=num//10
        if(rem==cnt):
            cnt+=1
    print(f"{rem} present {cnt} number of times")
    len-=1


# proper code:
num=8266621884355524111376881
d1={}

while num!=0:
    rem=num%10
    if rem not in d1:
        d1[rem]=1
    else:
        d1[rem]+=1
    num=num//10

for k,v in d1.items():
    print(k," -> ",v)

# Program to check given number is automorphic number or not.
# 6=>36. 6 is single digit and compare it with the last digit of its square. 
# 25^2=625. compare 25=25.



num=int(input("num: "))
temp1=num
sqr=num**2
len=0
while temp1!=0:
    len+=1
    temp1=temp1//10


rem=0
while(len>0):
    rem=sqr%10
    if(rem==num):
        print("automorphic")
rem=0
if(len==1):
    rem=sqr%10
    if(num==rem):
        print("automorphic")
    else:
        print("Not a automorphic")

# ass. given number is a facinating number or not. 
# 273*123=and concatinate the result. 
# 246+  861 +369


