#simple calculator
def add(a,b):
  print(a+b)
def sub(a,b):
  print(a-b)
def multi(a,b):
  print(a*b)
def div(a,b):
  print(a/b)
while True:
  ch=int(input('''enter your choice :
  1,ADDITION
  2,DIFFERENCE
  3,MULTIPICATION
  4,DIVISION
  5,EXIT'''))
  if ch==5:
    break
  x=int(input('enter the first number '))
  y=int(input('enter the second number '))
  if ch==1:
    add(x,y)
  elif ch==2:
    sub(x,y)
  elif ch==3:
    multi(x,y)
  elif ch==4:
    div(x,y)
  else:
    continue
