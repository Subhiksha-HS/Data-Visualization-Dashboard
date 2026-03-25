import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("data.csv")

# Display data
print(data)

# Average marks
data['Average'] = data[['Maths','Science','English']].mean(axis=1)

print("\nAverage Marks:")
print(data[['Name','Average']])

# Bar chart
plt.figure()
plt.bar(data['Name'], data['Average'])
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.title("Average Marks of Students")
plt.savefig("bar_chart.png")

# Pie chart
plt.figure()
plt.pie(data['Average'], labels=data['Name'], autopct='%1.1f%%')
plt.title("Marks Distribution")
plt.savefig("pie_chart.png")

# Line chart
plt.figure()
plt.plot(data['Name'], data['Maths'], marker='o', label='Maths')
plt.plot(data['Name'], data['Science'], marker='o', label='Science')
plt.plot(data['Name'], data['English'], marker='o', label='English')
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Subject-wise Marks")
plt.legend()
plt.savefig("line_chart.png")

# Show all graphs
plt.show()