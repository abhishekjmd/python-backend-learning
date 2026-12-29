import json
# num1 = int(input("Enter first number: "))
# try:
#     num2 = int(input("Enter second number: "))

#     result = num1 / num2
#     print(result)

# except ZeroDivisionError:
#     print("You cannot divide a number by zero")

# except ValueError:
#     print("Please enter numeric values")

# print("Program completed")


# salary calculation excersie

# try:
#     monthly_salary = int(input("Enter your monthly salary: "))
#     working_days = int(input("Enter the number of working days: "))
#     daily_salary = monthly_salary / working_days
# except ZeroDivisionError:
#     print("you cannot divide a number by zero")    

# except ValueError:
#     print("pls enter numeric value")

# else:
#     print("Salary calculated successfully")
#     print(daily_salary)

# Employee record reader
# try:
#     developer_name = input("Enter employee name: ")
#     with open("developers.json", "r") as file:
#         json_file = json.load(file)

#         for developer in json_file:
#             if developer["name"] == developer_name:
#                 print(developer)
#                 break
#         else:
#             print("Employee not found")

# except FileNotFoundError:
#     print("file not found")

# except ValueError:
#     print("Invalid Json data")

# else: 
#     print("Employee data loaded successfully")

# finally:
#     print("Employee lookup operation completed")


# Employee Registration

# try:
#     employee_name = input("enter employee name: ")
#     employee_age = int(input("enter employee age: "))

#     if not employee_name.strip():
#         raise ValueError("Employee name cannot be empty")
    
#     if employee_age < 18:
#         raise ValueError("Employee must be at least 18 years old")

# except ValueError as error:
#     print(error)    

# else: 
#     print("Employee registered successfully")

# finally:
#     print("Registration process completed")        


# Employee Registration program 2

class InvalidEmployeeAge(Exception):
    pass

try:
    employee_name = input("Enter employee name: ")
    employee_age = int(input("Enter employee age: "))

    if employee_age < 18:
        raise InvalidEmployeeAge
except InvalidEmployeeAge as error:
    print("employe age must be greater then 18")    

else: 
    print("Employee registered successfully")

finally:
    print("Registration process completed")        