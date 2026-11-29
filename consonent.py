s=input("enter a string :")
count=0
for i in s:
    if  i not in 'aeiouAEIOU':
        count+=1
print(count)

s="hello world"
count=sum(1 for c in s if c.isalpha() and c not in 'aeiouAEIOU')
print(count)
