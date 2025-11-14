# WAP to display the list after one left rotations. 
# l1=[11,22,33,44,55]
# print(l1)
# temp=l1[0]
# for i in range(len(l1)-1):
#     l1[i]=l1[i+1]
# l1[len(l1)-1]=temp
# print(l1)


# WAP to display the list after nth left rotations. 
l1=[11,22,33,44,55]
# print(l1)
n=int(input("Enter the number of rotations: "))
for i in range(n):
    temp=l1[0]
    for j in range(len(l1)-1):
        l1[j]=l1[j+1]
    l1[len(l1)-1]=temp
    print(l1)