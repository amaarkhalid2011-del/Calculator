print("CALCULATOR")
num1 = float(input("Enter number 1: "))
print("Choose the calulation.")
calculation = input("+, -, *, /: ")
num2 = float(input("Enter number 2: "))
if calculation == '+':
   a = num1 + num2
   print(a)
elif calculation == '-':
   b = num1 - num2
   print(b)
elif calculation == '*':
   c = num1 * num2
   print(c)
elif calculation == '/':
   d = num1 / num2
   print(d)
