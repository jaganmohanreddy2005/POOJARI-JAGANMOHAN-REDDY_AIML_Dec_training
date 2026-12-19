
# Create a list
marks = [78, 35, 92, 40, 61]

# Convert list into tuple
marks_tuple = tuple(marks)

# Display list and tuple
print("Student Marks List:", marks)
print("Student Marks Tuple:", marks_tuple)

# Display data types
print("List Data Type:", type(marks))
print("Tuple Data Type:", type(marks_tuple))

# Find highest and lowest marks
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))

# Count students scoring at least 40
passed = (marks[0] >= 40) + (marks[1] >= 40) + (marks[2] >= 40) + (marks[3] >= 40) + (marks[4] >= 40)

print("Number of Students Passed:", passed)

# Check marks within 0 to 100
valid = (0 <= marks[0] <= 100) and (0 <= marks[1] <= 100) and (0 <= marks[2] <= 100) and (0 <= marks[3] <= 100) and (0 <= marks[4] <= 100)

print("All Marks Within Valid Range:", valid)

# Modify list element
marks[0] = 85
print("Modified List:", marks)
