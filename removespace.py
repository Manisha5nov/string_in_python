s=input("enter a number :")
a=" "
print(s.replace(" ",""))

for i in s:
    if i != " ":
        a+=i
print(a)