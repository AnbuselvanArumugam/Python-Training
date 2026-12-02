a,b=map(int,input().split())
print(a+b)
print(a-b)
print(a*b)
if a<0 or b<0:
  q=abs(a)//abs(b)
  m=abs(a)%abs(b)
  print(q*-1)
  print(m*-1)
else:
  print(a//b)
  print(a%b)