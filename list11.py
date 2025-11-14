# WAp to flatten the given nested list into a single list.
l=[[1,2,3],4,5,[6],7,[8,9,11,12]]
print(l)
l2=[]
for i in l:
    if type(i)==list:
       for j in i:
            l2.append(j)
    else:
        l2.append(i)
        

# or
# for i in range(len(l)):
#     if type(l[i])!=list:
#         l2.append(l[i])
#     else:
#         for j in l[i]:
#             l2.append(j)
print(l2)