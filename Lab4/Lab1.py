
import pandas as pd

# Read CSV file
with open("students.csv", "r") as file:
    print(file.read())

# Validate records
valid = []
invalid = []

for index, row in data.iterrows():
    if pd.notna(row["Name"]) and pd.notna(row["Age"]):
        try:
            age = int(row["Age"])

            if age > 0:
                valid.append(row)
            else:
                invalid.append(row)

        except ValueError:
            invalid.append(row)
    else:
        invalid.append(row)

# Display results
print("Valid Records:")
print(pd.DataFrame(valid))

print("\nInvalid Records:")
print(pd.DataFrame(invalid))
