s=input("enter a chertacter :")
seen=set()
for i in s:
    if i in seen:
        print("repeted cherecter :",i)
        break
    seen.add(i)
else:
    print("nothing")
    
