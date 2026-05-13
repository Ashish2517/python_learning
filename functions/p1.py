import time


def timer(func):
    def calc():
        starttime = time.time()
        func()
        endtime = time.time()
        print(f'total time taken - {endtime- starttime}')
    return calc

@timer
def test():
    print("function start")
    time.sleep(2)
    print("function end")

test()

