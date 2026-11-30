s=input("enter a string :")
count=0
l=len(s)
for i in s:
    if i in 'aeiouAEIOU':
        count+=1
print(count)

s="hello world"
count=sum(1 for c in s if c in "aeiouAEIOU")
print(count)
