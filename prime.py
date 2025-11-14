# program to check whether the entered number is prime number or not. 
n=int(input("n: "))
if n>1:
    for i in range(2,n):
        if(n%i==0):
            print("Not a prime number")
            break
    else:
        print("It's a prime number")
else:
    print("it's not a prime number")
