# shifting zeroes
l1=[1,1,0,0,1,1,0,0,1,1,1,0,0,1,1]
zero=0
for i in range(len(l1)):
    if l1[i]==0:
        zero+=1

for i in range(len(l1)):
    if(i<zero):
        l1[i]=0
    else:
        l1[i]=1

print(l1)




# Using List
# l1=[1,1,0,0,1,1,0,0,1,1,1,0,0,1,1]
# l2=[]
# l3=[]
# for i in range(len(l1)):
#     if(l1[i]==0):
#         l2.append(l1[i])
#     else:
#         l3.append(l1[i])
# print(l2+l3)



