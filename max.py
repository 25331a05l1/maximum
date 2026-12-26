a=int(input("enter 1st number"))
b=int(input('enter 2nd number'))
c=int(input('enter 3rd number'))
if a>b and a>c:
      print('a is maximum=',a)
      if b<c:
          print('b is minimumm=',b)
      else:
            print('c is minimum=',c)
elif b>a and b>c:
    print('b is maximum=',b)
    if a<c:
        print('a is minimumm=',a)
    else:
         print('c is minimumm=',c)
else:
     print('c is maximum=',c)
     if a<b:
         print('a is minimumm=',a)
     else:
          print('b is minimumm=',b)
    
