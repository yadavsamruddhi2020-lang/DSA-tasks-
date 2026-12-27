# Student Marks Analyzer
# ● Input marks of N students in array.
# ● Sort & print top 3 marks and average score.

n = int(input("Enter number of students: "))

marks = []

for i in range(n):
    m = int(input("Enter marks: "))
    marks.append(m)

# Sort marks in descending order
marks.sort(reverse=True)

print("Sorted marks:", marks)

# Print top 3 marks
print("Top 3 marks:")

for i in range(min(3, n)):
    print(marks[i])

# Calculate average
total = 0

for i in range(n):
    total = total + marks[i]

average = total / n

print("Average marks:", average)