# WAP to display all the prime numbers present in the list along with its sum using functions. 

def prime(n):
    if n>1:
        for i in range(2,n):
            if(n%i==0):
                return False
        else:
            return True
    else:
        return False


l1=[2,7,12,9,5,21,35,1,2,5,11]
res=0
for i in range(len(l1)):
   if prime(l1[i]):
       print(l1[i],end=" ")
       res+=l1[i]
print("Sum of All the prime NUmbers: ",res)

   
