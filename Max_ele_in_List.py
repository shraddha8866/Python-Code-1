# WAP to find the "maximum element" in the list.
# l1=[2,11,6,8,1,4,13,20]
# max_ele=l1[0]
# for i in range(len(l1)):
#     if(max_ele<l1[i]):
#         max_ele=l1[i]
#         ind=i
# print(max_ele," is present at the index of ",ind)

# WAP to find the "Minimum element" in the list.
l1=[2,11,6,8,1,4,13,20]
min_Ele=l1[0]
for i in range(len(l1)):
    if(min_Ele>l1[i]):
        min_Ele=l1[i]
        ind=i
print(min_Ele," is present at the index of ",ind)

print()
# Finding the length without using len().
cnt=0
for i in l1:
    cnt+=1
print("Total element present in the list is ",cnt)