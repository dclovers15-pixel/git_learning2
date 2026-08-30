import csv


class_name = input("Enter class name: ")
students = int(input("Enter number of students: "))

with open("classes.csv", "a") as file :
    writer = csv.DictWriter(file, fieldnames=["class_name", "students"])
    writer.writeheader()
    writer.writerow({"class_name" : class_name,"students" : students})