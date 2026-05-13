def twice(func):
    def run():
        func()
        func()
    return run


@twice
def hello():
    print("hello")

hello()