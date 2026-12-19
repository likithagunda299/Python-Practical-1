import csv
import json
import requests
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Function to calculate total marks
def calculate_total(marks):
    return sum(marks)


# Function to calculate grade
def calculate_grade(total):
    if total >= 250:
        return "A"
    elif total >= 200:
        return "B"
    elif total >= 150:
        return "C"
    else:
        return "D"


# Function to read student records from CSV
def read_students(filename):
    students = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            marks = [
                int(row["python"]),
                int(row["java"]),
                int(row["dbms"])
            ]

            total = calculate_total(marks)
            grade = calculate_grade(total)

            student = {
                "id": int(row["id"]),
                "name": row["name"],
                "marks": marks,
                "total": total,
                "grade": grade
            }

            students.append(student)

    return students


# Function to fetch supplementary data from API
def fetch_api_data():
    try:
        url = "https://jsonplaceholder.typicode.com/users"

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        supplementary_data = {}

        for user in data:
            supplementary_data[str(user["id"])] = {
                "email": user["email"],
                "city": user["address"]["city"]
            }

        print("Data fetched successfully from API!")

        return supplementary_data

    except requests.RequestException:
        print("API unavailable. Using sample JSON file.")

        with open("sample.json", "r") as file:
            return json.load(file)


# Function to combine student and API data
def combine_data(students, api_data):

    for student in students:
        student_id = str(student["id"])

        extra_data = api_data.get(
            student_id,
            {"email": "Not available", "city": "Not available"}
        )

        student["email"] = extra_data["email"]
        student["city"] = extra_data["city"]

    return students


# Function to save combined data into JSON
def save_json(data, filename):

    filepath = os.path.join(BASE_DIR, filename)

    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)

    print("Combined data saved successfully!")

# Main function
def main():

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    students = read_students(os.path.join(BASE_DIR, "students.csv"))

    api_data = fetch_api_data()

    final_data = combine_data(students, api_data)

    save_json(final_data, "final_students.json")

    print("\nSTUDENT RECORDS")
    print("--------------------------")

    for student in final_data:
        print("Name:", student["name"])
        print("Total Marks:", student["total"])
        print("Grade:", student["grade"])
        print("Email:", student["email"])
        print("City:", student["city"])
        print("--------------------------")


# Program execution
if __name__ == "__main__":
    main()
