s=input("enter a string :")
a='m'
print(s.count(a))

count=0
for i in s:
    if i==a:
        count+=1
print(count)

