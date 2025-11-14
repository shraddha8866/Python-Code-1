# display the duplicate elements present in the given list
l=[1,1,1,2,3,3,2,4,4,1,2,3,4,5]
print(l)
# first method. simple.....
# l2=[]
# for i in range(len(l)):
#     if l.count(l[i])>1 and l[i] not in l2:
#         l2.append(l[i])
     

# print(l2)


# second methods. 
# c=0
# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[i]==l[j]:
#             c+=1
#             l[j]='@'

#     if c!=0 and l[i]!='@':
#         print(l[i],end=" ")
#     c=0