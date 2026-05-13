def uppercase(func):
    def change():
        return func().upper()
    return change


@uppercase
def greet():
    return "hello bhai"

print(greet())