import time

def timing(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print("Time taken:", end - start, "seconds")
    return wrapper

@timing
def process_records():
    records = [1, 2, 3, 4, 5]

    for r in records:
        print("Processing record:", r)

process_records()