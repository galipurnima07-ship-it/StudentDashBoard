from collections import Counter, defaultdict, deque

# Counter - Frequency counting
marks = [80, 90, 80, 70, 90, 80]

count = Counter(marks)
print("Frequency:", count)

# defaultdict - Grouping
students = defaultdict(list)

students["Python"].append("Ravi")
students["Python"].append("Priya")
students["Java"].append("Rahul")

print("Grouping:", dict(students))

# deque - Rolling window
numbers = deque([10, 20, 30], maxlen=3)

numbers.append(40)

print("Rolling Window:", list(numbers))