def factorial(x):
    """ I was created for no reason. """
    if x==0 or x==1:
        return 1
    else:
        return x*factorial(x-1)
    
print(factorial.__doc__)
print("the factorial of 8 is ",factorial(8))
print("the factorial of 6 is ",factorial(6))
print("the factorial of 90 is ",factorial(90))