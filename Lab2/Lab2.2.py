import tracemalloc

# Generator to read file line by line
def read_file(filename):
    with open(filename, "r") as file:
        for line in file:
            yield line

# Memory usage using generator
tracemalloc.start()

for line in read_file("large.txt"):
    pass

current, peak = tracemalloc.get_traced_memory()
print("Generator memory:", peak, "bytes")

tracemalloc.stop()


# Memory usage using readlines()
tracemalloc.start()

with open("large.txt", "r") as file:
    lines = file.readlines()

current, peak = tracemalloc.get_traced_memory()
print("Readlines memory:", peak, "bytes")

tracemalloc.stop()