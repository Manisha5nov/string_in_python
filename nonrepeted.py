s=input("enter a string :")
for i in s:
    if s.count(i)==1:
        print('not repeted cher :',i)
        break
    else:
        print('repeted :',i)
        
