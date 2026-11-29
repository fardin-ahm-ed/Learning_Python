#Function is a block o code that perform specific task
# def hello():
#     print("Hello")

# hello() #fnx call

# def sum(a,b):
#     sum = a+b
#     return sum

# x = 3
# y = 4
# ans=sum(x,y)
# print(ans)

# def sum(a,b=1):
#     return a+b

    
# print(sum(5,4))

#lamda function

# sum =lambda a,b,c:a+b+c

# print(sum(4,5,6))

#waf to print factorial of 'n'


def calc_factorial(n):
    fact=1
    for i in range(1,n+1):
        fact *= i

    return fact

result =calc_factorial(5)

print(result)