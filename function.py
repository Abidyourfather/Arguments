def equation(a=0,b=0): # a = 0 and b = 0 are default argument

    ''' Doc string: Firstly the input we give it get add and then it get square  '''


    result = (a+b)**2
    return result

outcome = equation(10,10)  #This is positional Argument
print(outcome) 
print(equation.__doc__)


def cube(num):
    ''' We use this program to find anyy number cube. '''
    return num * num * num 

num = int(input("Enter a number for cube :"))
print(f"The cube of {num} is {cube(num)}")
print(cube.__doc__)


def factorial(n):
    if n == 0 or n == 1:  #
        return 1 
    else:
        return n * factorial(n - 1)
# Input From user
num = int(input("Enter a number : "))

# Check if the number is negetive 
if num < 0:
    print("Factorial does not exist for negative numbers")
else:
    print(f"The factorial of {num} is {factorial(num)}")