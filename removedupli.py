s=input("enter a cherechter :")
dup=""
for i in s:
    if i not in dup:
        dup+=i
print(dup)
