import pandas as pd

with open("students.csv", "r") as file:
    lines = file.readlines()

lines =lines[1:]
for x in lines:
    x = x.strip()
    parts = x.split(",")
    name = parts[0]
    grade = parts[3]
    print(name+ ": " +grade+ "\n")

#Average grade
def average_grade():
    totalGrade = 0
    for x in lines:
        x = x.strip()
        parts = x.split(",")
        grade = parts[3]
        totalGrade = totalGrade+ int(grade)
        
    count = len(lines)
    totalGrade = totalGrade/count
    return totalGrade   

average = average_grade()
print("STUDENT PERFORMANCE REPORT")
print("===========================\n")
print(f"The average grade is {average}")

# Higest Grade
def top_student():
    maxGrade = 0
    nameOfTopStudent = ""

    for x in lines:
        x = x.strip()
        parts = x.split(",")
        grade = parts[3]
        name = parts[0]
        if maxGrade<int(grade):
            maxGrade = int(grade)
            nameOfTopStudent = name
    return maxGrade, nameOfTopStudent  

maxGrade, nameOfTopStudent = top_student()
print(f"Top Student: {nameOfTopStudent} ({maxGrade})")

# Lowest Grade
def min_grade():
    minGrade = 100
    nameOfStudent = ""
    for x in lines:
        x = x.strip()
        parts = x.split(",")
        grade = parts[3]
        name = parts[0]
        if minGrade>int(grade):
            minGrade = int(grade)
            nameOfStudent = name    
    return minGrade, nameOfStudent

lowestGrade, nameOfStudent = min_grade()
print(f"Lowest Student: {nameOfStudent} ({lowestGrade})")

# How many students per course
def num_students_per_course():
    data = pd.read_csv("students.csv")
    return data.groupby("Course").size()

print(num_students_per_course())
print("\n===========================")

# Writing Report
studentSummary = open("report.txt", "w")
studentSummary.write("STUDENT PERFORMANCE REPORT")
studentSummary.write("\n===========================\n")
studentSummary.write("Average Grade: "+ str(average))
studentSummary.write("\nHighest Grade: " + str(maxGrade))
studentSummary.write("\nLowest Grade: " + str(lowestGrade))
studentSummary.write("\n===========================\n")
studentSummary.write(f"Top Student: {nameOfTopStudent} ({maxGrade})")
studentSummary.write(f"\nLowest Student: {nameOfStudent} ({lowestGrade})\n")
studentSummary.write("===========================\n")
studentSummary.write(str(num_students_per_course()))
studentSummary.write("\n===========================\n")
studentSummary.close()

info = open("report.txt", "r")
print(info.read())