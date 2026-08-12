import numpy as np

marks = np.array([
    [80, 75, 90],
    [60, 70, 65],
    [95, 90, 85],
    [55, 60, 58],
    [88, 92, 90]
])

# Total marks of each subject
print("Total marks of each subject:", np.sum(marks, axis=0))

# Average marks of each student
print("Average mark of each student:", np.mean(marks, axis=1))

# Total marks of each student
total_marks = np.sum(marks, axis=1)
print("Total marks of each student:", total_marks)

# Students with the highest total
highest_total = np.max(total_marks)
print("Highest total:", highest_total)
print("Students with highest total:", np.where(total_marks == highest_total)[0] + 1)

# Standard deviation
print("Standard deviation:", np.std(marks))

# Overall class average
print("Average mark of whole class:", np.mean(marks))

# Subject-wise averages
print("Average mark in Python:", np.mean(marks[:, 0]))
print("Average mark in SQL:", np.mean(marks[:, 1]))
print("Average mark in ML:", np.mean(marks[:, 2]))

# Highest and lowest individual marks
print("Highest mark:", np.max(marks))
print("Lowest mark:", np.min(marks))