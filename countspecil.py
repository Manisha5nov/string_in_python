s=input("enter a string :")
count=0
for i in s :
    if not  i.isalnum():
        count+=1
print(count)

s="sdfghjkl@##"
print(sum(1 for c in s if not c.isalnum() and not c.isspace()))
