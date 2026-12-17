def decorator(func):
    def show():
        print("Welcome!")
        func()
    return show

@decorator
def hello():
    print("Hello Student")

hello()