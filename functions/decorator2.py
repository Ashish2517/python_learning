def decorator(func):
    def enhance():
        print("uth jao bhai")
        func()
        print("kya plan hai aaj ka")      
    return enhance


@decorator
def hello():
    print("hello bhai")

hello()

