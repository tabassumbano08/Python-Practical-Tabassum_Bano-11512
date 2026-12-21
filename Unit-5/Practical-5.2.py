# Name : Tabassum Bano
# ERP-Id : RU-25-11512
# Unit : 05
# Question : 02




# Que : Multi-Chart Student Performance Report Pandas + Matplotlib: Bar, Pie & Histogram Charts

import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create Student DataFrame
data = {
    "Name": ["Aman", "Rahul", "Priya", "Ravi", "Neha",
             "Ankit", "Pooja", "Karan", "Sneha", "Amit",
             "Rohit", "Simran", "Vikas", "Riya", "Manish",
             "Sonal", "Arjun", "Kavita", "Deepak", "Nisha"],

    "Python": [85, 70, 90, 45, 65, 55, 80, 75, 95, 60,
               88, 72, 48, 92, 67, 81, 77, 59, 86, 73],

    "Java": [80, 75, 95, 50, 60, 65, 85, 70, 90, 55,
             82, 78, 45, 88, 72, 84, 76, 61, 89, 74],

    "Maths": [90, 65, 85, 40, 70, 60, 75, 80, 95, 68,
              86, 74, 50, 91, 69, 83, 79, 57, 88, 72],

    "English": [75, 80, 90, 55, 65, 70, 85, 75, 92, 60,
                81, 77, 48, 89, 73, 82, 78, 63, 87, 71],

    "DSA": [88, 72, 94, 45, 68, 62, 82, 78, 96, 58,
            85, 75, 42, 93, 70, 86, 80, 56, 90, 74]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

# Step 2: Calculate subject average
subjects = ["Python", "Java", "Maths", "English", "DSA"]

average = df[subjects].mean()

print("\nSubject Average:")
print(average)

# Step 3: Calculate total marks
df["Total"] = df[subjects].sum(axis=1)

# Step 4: Calculate percentage
df["Percentage"] = df["Total"] / 5

# Step 5: Assign grades
def grade(per):
    if per >= 90:
        return "A"
    elif per >= 80:
        return "B"
    elif per >= 70:
        return "C"
    elif per >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("\nFinal Student Result:")
print(df)

# Step 6: Bar Chart
plt.figure(figsize=(9, 5))

bars = plt.bar(average.index, average.values)

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis="y", alpha=0.3)

plt.savefig("bar_chart.png", dpi=300)
plt.show()

# Step 7: Pie Chart
grade_count = df["Grade"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    grade_count.values,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=[0.1] + [0] * (len(grade_count) - 1)
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")

plt.savefig("pie_chart.png", dpi=300)
plt.show()

# Step 8: Histogram
plt.figure(figsize=(9, 5))

plt.hist(df["Percentage"], bins=6, edgecolor="black")

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)

plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll Charts Saved Successfully!")
