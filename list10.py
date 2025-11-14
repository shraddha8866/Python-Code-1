# WAP to convert the given list into the small chunks of size n. 
# gd. 
l=[1,1,2,3,3,2,4,4,7,2,3,4,5]
n=int(input("Enter the chunks size "))
l2=[]
# if n=3, [[1,1,2],[3,3,2][4,4,7][2,3,4],[5]]
for i in range(0,len(l),n): 
    l2.append(l[i:i+n])
    # or l2+=[l[i:p]]

print(l2)


    

