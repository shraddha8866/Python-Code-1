# 1 A * C * E * G * I
n=int(input("n: "))
val=ord('A')
for i in range(1,n+1):
    if(i==1):
        print(1,end=" ")
    elif(i%2==0):
        print(chr(val),end=" ")
        val+=2
    else:
        print("*",end=" ")

