# 7-2-26    DAY-19

#                                                           GLOBAL AND LOCAL VARIABLES (SCOPE OF VARIABLES)

# GLOBAL VARIABLE:
# A VARIABBLE IS DEFINED ABOVE THE FUNCTION AND IS ACCESSIBLE TO THE ENTIRE GLOBAL SPACE IS CALLED GLOBAL VARIABLE.

# FIRST CASE OF GLOBAL VARIABLE

'''a=3
def check():
    print("Inside value is:",a)
check()
print("Outside value is:",a)


# SECOND CASE OF GLOBAL VARIABLE

a=3
def check():
    a=5
    a=a**2
    print("Inside value is:",a)
check()
print("Outside value is:",a)

# THIRD CASE OF BOTH GLOBAL AND LOCAL VARIABLES

a=4
def check():
    a=5
    print("inside a=",a)
    a=10
    print("updated a=",a+5)
    b=13 # LOCAL VARIABLE
    b=b+a
    print("value of b=",b)
check()
print("outside a=",a)'''
'''print("b=",b) #error because b is defined inside function not outside'''

'''a=4
b=5
def check():
    a=5
    print("inside a=",a)
    a=10
    print("updated a=",a+5)
    b=13 # LOCAL VARIABLE
    b=b+a
    print("value of b=",b)
check()
print("outside a=",a)
print("outside b=",b) #no error because b is defined inside and outside of function'''


# USAGE OF GLOBAL KEYWORD

'''a=9
def final():
    global a
    print("inside a=",a)
    a=4
    print("updated a=",a)
    b=17
    b=b+a
    print("inside b=",b)
final()
print("outside a=",a) # a=4 because carry forward updated value
#print("outside b=",b) # error because b is not global


a=9
def final():
    global a,b
    print("inside a=",a)
    a=4
    print("updated a=",a)
    b=17
    b=b+a
    print("inside b=",b)
final()
print("outside a=",a) # a=4 because carry forward updated value
print("outside b=",b) # b=21 because carry forward updated value'''

#                                                              GENERATORS

# a=[expr for var in collection/range]

'''a=[i for i in range(16)] # list comprehension
print(a)
print(type(a))

a=(i for i in range(16)) # generator usage 
print(a) # expr is wrong so error
print(type(a))

a=(i for i in range(16)) # generator usage 
print(a) # expr is wrong so error
print(*a) #prints as single elements
print(type(a))

a=(i for i in range(16)) # generator usage 
print(a) # expr is wrong so error
print(list(a)) #prints as elements in list
print(type(a))

a=(i for i in range(16)) # generator usage 
print(a) # expr is wrong so error
print(tuple(a)) #prints as elements in tuple
print(type(a))

a=(i for i in range(16)) # generator usage 
print(a) # expr is wrong so error
print(set(a)) #prints as elements in set (generally st is unordered but due to usage of range it prints orderly)
print(type(a))

a=(i for i in range(16)) # generator usage 
print(a) # expr is wrong so error
print(dict(a)) #error because dict needs key-value pairs
print(type(a))'''

#                                                                   YIELD KEYWORD

'''a,b=[int(x) for x in input("Enter the values:").split(",")]
def check(a,b):
    while a<b:
        yield a # prints value
        a=a+1
        yield a # prints value and passes for next iteration
print(check(a,b)) #error because * is used for generators yield is a generator keyword'''


'''a,b=[int(x) for x in input("Enter the values:").split(",")]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b)) # if yield given once it prints only one time here we used two times so prints two times'''


'''a,b=[int(x) for x in input("Enter the values:").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        return a
print(*check(a,b)) # error because * is used only for generators (return doesnot accept *)'''


'''a,b=[int(x) for x in input("Enter the values:").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        return a # directly returns a because it return terminates the entire loop
print(check(a,b))'''


#                                                         DIFFERENCE  BETWEEN YIELD AND RETURN

def mygen():
    return "python"
    return "java"
    return "c"
print(mygen()) # returns only python

def mygen():
    return "python","java","c"
print(*mygen())

def mygen():
    yield "python"
    yield "java"
    yield "c"
print(*mygen()) #prints in one line

# NEXT() it prints one by one written in yield
d=mygen()
print(next(d)) # prints python
print(next(d)) # prints java
print(next(d)) # prints c
#print(next(d))#error = stop iteration
