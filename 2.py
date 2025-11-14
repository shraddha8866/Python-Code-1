# WAP to print the missing elements between given elements. 
l1=[2,10,18,28,36,49,57]
for i in range(len(l1)-1):
    val1=l1[i]
    val2=l1[i+1]
    for i in range(val1,val2):
        print(i,end=" ")