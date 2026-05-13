isloggedin = True

def logincheck(func):
    def check():
        if isloggedin is True:
            func()
        else:
            print("access denied")
    return check
@logincheck
def profile():
    print("welcome to profile")

profile()