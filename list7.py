# Print the occurence of each character present in the list. 
l=[1,1,2,3,3,2,4,4,1,2,3,4,5]
d={}
for i in range(len(l)):
    if l[i] not in d:
        d[l[i]]=1
    else:
        d[l[i]]+=1

print(d)