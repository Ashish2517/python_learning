def smartdivide(func):
    def functionality(a,b):
        if b == 0:
            print("0 is not divisible")
        else:
            func(a,b)
    return functionality


@smartdivide
def divide(a,b):
    print(a/b)

a= float(input("enter a number"))
b = float(input("enter a number"))
divide(a,b)