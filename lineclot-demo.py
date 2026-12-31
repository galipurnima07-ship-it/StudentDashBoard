import matplotlib.pyplot as plt

student = ["Devaki", "Kiranmyee", "Deekshith", "Purnima"]
hours = [10, 8, 12, 6]
# Create line plot
plt.plot(student, hours, color="purple", linewidth=3, linestyle="--", marker="o")
plt.xlabel("Students")
plt.ylabel("Hours")

plt.title("Student Study Hours")
plt.xlabel("Student Names")
plt.ylabel("Student Hours")
# Display chart
plt.show()