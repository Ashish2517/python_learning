num1 = float(input('enter first number = '))
num2 = float(input('enter second number = '))
operation = input('enter your choice(+,-,*,/,//,%,**)')

if operation == "+":
    print(f'addition : {num1+num2}')

elif operation == "-":
    print(f'subtraction : {num1-num2}')

elif operation =="*":
    print(f'multiplication : {num1*num2}')

elif operation == "/":
    print(f'division : {num1/num2}')

elif operation == "//":
    print(f'floor division : {num1//num2}')

elif operation == "%":
    print(f'remainder : {num1%num2}')

elif operation == "**":
    print(f'power : {num1**num2}')

else:
    print('not valid operation')