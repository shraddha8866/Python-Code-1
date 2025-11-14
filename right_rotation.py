# WAP to rotate the given list for the 
l1=[11,22,33,44,55]
for i in range(len(l1),0,-1):
    temp=l1[len(l1)-1]
    # l1[len(l1)-1]=l1[len(l1)-2]
    l1[i]=l1[i-1]
    print(l1)