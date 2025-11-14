l=[123,456,789]
ans=[]
def sum_val(n):
    sum=0
    while n!=0: 
        rem=n%10
        sum=sum+rem
        n=n//10
    return sum

for i in range(len(l)):
    ans.append(sum_val(l[i]))
    # without append also we can use.

print(l)
print(ans)
