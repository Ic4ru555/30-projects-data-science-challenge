#Advanced Calulator

def operation_system(num1,num2,op):
    if op == "+":
        result= num1+num2
    elif op == "-":
        result= num1-num2
    elif op == "*":
        result= num1*num2
    elif op == "/":
        try:
           result= num1/num2
        except ZeroDivisionError:
            return 'cant divide with Zero'
        
    elif op == "**":
        result= num1**num2
    elif op == "%":
        result= num1%num2
    else:
        return f'{op} is not valid3'

    return result
while True:
    op_s=input('Enter your operation: ')
    if op_s=='done':
        break
    try:
       num_1=float(input('Enter your 1st number: '))
       num_2=float(input('Enter your 2nd number: '))
    except:
        print('invalid input')
    
    
    
    
    print(operation_system(num_1,num_2,op_s))
    
    
