# print("Hello dunia")
#waf to print factorial of 'n'
# def calc_factorial(n):
#     fact =1
#     for i in range(1,n+1):
#         fact*=i

#     return fact

# result = calc_factorial(6)
# print(result)

# add_lamda = lambda x,y:x+y
# print(add_lamda(3,5))

def is_prime(n):
    if n<2:
        return False

    for i in range(2,n+1):
        if n%i==0:
            return False
        else:
            return True

result =is_prime(4)
print(result)
