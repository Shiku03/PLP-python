a= int(input("Enter your first number: "))
b=float(input("Enter your second number: "))
sign = input("Enter mathematical sign: ")

if sign == "+":
    result = a+b

elif sign == "-":
    result = a-b

elif sign == "*":
    result = a*b

elif sign == "/":
    if b != 0:
     result = a/b
    else:
        result="Cannot perform division"

else:
    result="Invalid arithmetic sign"



print(result)
