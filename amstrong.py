num=int(input("enter a number:"))
power=len(str(num))
rev=0
temp=num
while num >0:
    digit=num%10
    rev=rev+digit**power
    num=num//10
if rev==temp:
  print("amstrong numberis")
else:
   print("not amstrong number")
