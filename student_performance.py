import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: Student Information

names = ["Ramya", "Priya", "Sita", "Anu", "Ravi"]

python_marks = [85, 90, 70, 95, 60]
sql_marks = [80, 85, 75, 90, 65]
django_marks = [90, 80, 80, 85, 70]

# STEP 2: NumPy Arrays

python_array = np.array(python_marks)
sql_array = np.array(sql_marks)
django_array = np.array(django_marks)

# STEP 3: Calculate Total and Average

total = python_array + sql_array + django_array

average = total / 3

# Find percentage
percentage = (total / 300) * 100


# STEP 4: Create Pandas DataFrame

data = {
    "Name": names,
    "Python": python_array,
    "SQL": sql_array,
    "Django": django_array,
    "Total": total,
    "Average": average,
    "Percentage": percentage
}

df = pd.DataFrame(data)

# STEP 5: Pass or Fail

df["Result"] = np.where(df["Average"] >= 40, "Pass", "Fail")

# STEP 6: Display Student Report

print("\n========== STUDENT PERFORMANCE REPORT ==========")

print(df.to_string(index=False))

# STEP 7: Highest and Lowest Marks

print("\n========== TOP PERFORMER ==========")

top_student = df.loc[df["Average"].idxmax()]

print(top_student)

print("\n========== LOWEST PERFORMER ==========")

lowest_student = df.loc[df["Average"].idxmin()]

print(lowest_student)

# STEP 8: Subject-wise Average

print("\n========== SUBJECT-WISE AVERAGE ==========")

print("Python Average:", np.mean(python_array))
print("SQL Average:", np.mean(sql_array))
print("Django Average:", np.mean(django_array))

# STEP 9: Save Data into CSV

df.to_csv("student_results.csv", index=False)

print("\nStudent report saved successfully!")

# MATPLOTLIB VISUALIZATION

# CHART 1: Student-wise Average Marks

plt.figure(figsize=(9, 5))

plt.bar(names, average)

plt.xlabel("Student Names")
plt.ylabel("Average Marks")
plt.title("Student-wise Average Marks")

plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()

# CHART 2: Subject-wise Average Marks

subjects = ["Python", "SQL", "Django"]

subject_averages = [
    np.mean(python_array),
    np.mean(sql_array),
    np.mean(django_array)
]

plt.figure(figsize=(9, 5))

plt.bar(subjects, subject_averages)

plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.title("Subject-wise Average Performance")

plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()

# CHART 3: Student Performance Comparison

x = np.arange(len(names))

width = 0.25

plt.figure(figsize=(10, 6))

plt.bar(x - width, python_array, width, label="Python")
plt.bar(x, sql_array, width, label="SQL")
plt.bar(x + width, django_array, width, label="Django")

plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Performance Comparison")

plt.xticks(x, names)
plt.ylim(0, 100)

plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()


print("\n========== PROJECT COMPLETED SUCCESSFULLY ==========")