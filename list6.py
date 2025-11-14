# l1=['1','l','$','u','2','h','a','#','r','3','r','4']
# # length=len(l1)
# # for i in range(len(l1)):
# #     if(l1[i].isalnum() and l1[length-1].isalnum()):
# #         temp=l1[i]
# #         l1[i]=l1[length-1]
# #         (l1[length-1])=temp
# #         length-=1

# # print(l1)
# # 85% it's correct. 





# # ascii values of 0=48 and 9 is 57
# # ascii values of a =97 and z=122.


# # First Approach
# # Steps: 1.Count all the numbers and characters. 2. craete a new list which accept the total values based on the count. 3. iterate through all values and append only numbers and characters to the new list. 4. reverse the new list. 5. iterate till the end of l1 list and if it is characters or numbers overide with l2 list. 
# l1=['1','l','$','u','2','h','a','#','r','3','r','4']
# print(l1)

# # count characters and numbers in l1
# cnt=0
# for i in range(len(l1)):
#     if ord(l1[i])>=48 and ord(l1[i])<=57 or ord(l1[i])>=97 and ord(l1[i])<=122:
#         cnt+=1
# # print(cnt)

# # create a new list based on the cnt.
# l2=[None]*cnt
# # print(l2)

# # add only characters and numbers to new list.
# j=0
# for i in range(len(l1)):
#     if ord(l1[i])>=48 and ord(l1[i])<= 57 or ord(l1[i])>=97 and ord(l1[i])<=122:
#         l2[j]=l1[i]
#         j=j+1
# # print(l2)

# # reverse the list
# l2=l2[::-1]
# # print(l2)


# j=0
# for i in range(len(l1)):
#     if ord(l1[i])>=48 and ord(l1[i])<= 57 or ord(l1[i])>=97 and ord(l1[i])<=122:
#         l1[i]=l2[j]
#         j+=1

# print(l1)

# # method 2:ss
# # craete a function to check the value is num or char and return True or False. 
# # def    a:
# #   condition return True or false.
# # iterate through the end of list l1. 

def is_num_chr(val):
    if ord(l1[val])>=48 and ord(l1[val])<= 57 or ord(l1[val])>=97 and ord(l1[val])<=122:
        return True
    else:
        return False
    

l1=['1','l','$','u','2','h','a','#','r','3','r','4']
print(l1)
j=len(l1)-1
for i in range(len(l1)):
    if is_num_chr(i) and is_num_chr(j):
        l1[i],l1[j]=l1[j],l1[i]
        j=j-1
    

# trace it. small error is there. 
    

print(l1)




















# # bubble sort :