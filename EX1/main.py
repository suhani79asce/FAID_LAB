import csv
import json
import requests
import os

folder = os.getcwd()

# Automatically create CSV file
csv_file = os.path.join(folder, "students.csv")

with open(csv_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Roll_No", "Name", "Python", "Maths", "Science"])
    writer.writerow([101, "Ravi", 90, 85, 95])
    writer.writerow([102, "Raju", 75, 80, 70])
    writer.writerow([103, "Sai", 60, 65, 70])
    writer.writerow([104, "Krishna", 50, 55, 60])


# Function to calculate grade
def calculate_grade(total):
    average = total / 3

    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "D"


# Read CSV file
students = []

with open(csv_file, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        python = int(row["Python"])
        maths = int(row["Maths"])
        science = int(row["Science"])

        total = python + maths + science
        average = total / 3

        grade = calculate_grade(total)

        student = {
            "Roll_No": row["Roll_No"],
            "Name": row["Name"],
            "Total": total,
            "Average": round(average, 2),
            "Grade": grade
        }

        students.append(student)


# Display results
print("Student Results:")

for student in students:
    print(student)


# Fetch API data
url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

if response.status_code == 200:
    api_data = response.json()
    print("\nAPI Data Fetched Successfully!")
else:
    api_data = []
    print("Error fetching API data")


# Combine data
combined_data = {
    "student_records": students,
    "supplementary_api_data": api_data
}


# Save JSON file
json_file = os.path.join(folder, "student_results.json")

with open(json_file, "w") as file:
    json.dump(combined_data, file, indent=4)

print("\nData successfully saved to JSON file!")
