##Bestimmung von x in einer Gleichung: ax²+bx+c=0

a=float(input("gibt a ein ="))
b=float(input("gibt b ein ="))
c=float(input("gibt c ein ="))

##Determinanteberechnung (D)

D= b**2-4*a*c
print("Diskriminante ist gleich",D)

##Bestimmung von x

import math
if D==0:
   x= b/(2*a)
   print("Die Werte von x ist",x)
elif D>0:
     x1=(b-math.sqrt(D))/(2*a) 
     x2=(b+math.sqrt(D))/(2*a)
     print("Die Werte von x1 ist",x1)
     print("Die Werte von x2 ist",x2)
else :
     print("x hat keine Werte")
