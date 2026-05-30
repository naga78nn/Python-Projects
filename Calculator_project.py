#Simple Calculator Project

#askning two inputs 
num1=int(input('enter first number: '))
num2=int(input('enter second number: '))

#choosing a Operation['+', '-', '*', '/']
operator=input('enter an Operator +, -, *, / : ')

if operator == '+':
    print(f'Addition of num1 and num2 is : {num1+num2}')
elif operator == '-':
    print(f'Subtraction of num1 and num2 is : {num1-num2}')
elif operator == '*':
    print(f'Multiplication of num1 and num2 is : {num1*num2}')
elif operator == '/':
    print(f'Division of num1 and num2 is : {num1/num2}') 
else:
    print('Invalid Operator')
