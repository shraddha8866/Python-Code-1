l1=[2,4,6,8,10]
l2=[]
for i in l1:
    prod=1
    for j in l1:
        if i!=j:
            prod=prod*j
    l2.append(prod//i)

print(l2)