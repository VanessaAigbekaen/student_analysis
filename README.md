# Student Performance Analysis System

## Overview

This project is a beginner Python data analysis project that reads student data from a CSV file and generates a performance report. The goal of the project was to practise working with files, loops, functions, and basic data analysis techniques using Python.

## Features

* Read and process data from a CSV file
* Skip the header row when reading the file
* Extract student names and grades
* Calculate the average grade
* Find the highest grade
* Find the lowest grade
* Count the number of students in each course
* Generate a summary report and save it to a text file

## Technologies Used

* Python
* Pandas
* CSV Files

## How the Project Works

1. Open and read the CSV file containing student data.
2. Skip the header row.
3. Clean each line by removing unnecessary spaces.
4. Split each line into separate values using commas.
5. Extract the required information such as names, courses, and grades.
6. Perform calculations and analysis on the data.
7. Save the analysis results into a report file.

## Sample Output

# STUDENT PERFORMANCE REPORT

Average Grade: 76.75

Highest Grade: 91

Lowest Grade: 65

Students Per Course:

* Computing: 2
* Business: 1
* Engineering: 1

## What I Learned

Through this project, I improved my understanding of:

* File handling using `with open()`
* Lists and string manipulation
* Functions in Python
* Data aggregation (average, maximum, minimum)
* Using Pandas for grouping and analysis
* Writing results to external text files

## Future Improvements

* Add visualisations using Matplotlib.
* Store the data in a SQL database instead of a CSV file.
* Build a simple user interface for the system.
