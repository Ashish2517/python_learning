"""
burger - function
extra cheese - extra feature
decorator - a function that takes another function as an argument, adds some kind of functionality and returns another function without modifying the source code of the original function
"""

def my_decorator(func):
    def wrapper():
        print("before the function is called")
        print(func())
        print("after the function is called")
    return wrapper

@my_decorator
def say_hello():
    return "hello"

say_hello()
