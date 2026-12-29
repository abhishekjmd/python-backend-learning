import os 
import shutil
from pathlib import Path
# with open("developers.txt", "w") as file:
#     for i in range(3):
#         name = input("Enter developer name: ")
#         file.write(name + "\n")


# with open("developers.txt", "r") as file:
#   count = 0
  
#   while True:
#     developer = file.readline()
#     count += 1
    
#     if not developer:
#         break
#     print(f"{count}: {developer.strip()}")     


# with open("developers.txt", "a") as file:
#     name = input("Enter developer name: ")
#     file.write(name + "\n")



# with open("developers.txt", "a") as file:
#     num = int(input("How many developers you want to add: "))
#     for i in range(num):
#         name = input("Enter developer name: ")
#         file.write(name + "\n")
# print("All developers added successfully")        


# with open("developers.txt", "r") as file:
#     print("Position", file.tell())
#     print(file.read(5))
#     print("Position", file.tell())
#     file.seek(0)
#     print("Position", file.tell())
#     print(file.read(3))
#     print("Position", file.tell())


# if os.path.exists("developers.txt"):
#     print("file exists")
# else:
#     print("file does not exist")
# 


# if not os.path.exists("ai_engineer"):
#     os.mkdir("ai_engineer")
#     print("Directory created successfully")    
# else:
#     print("Directory already exists")


# files = os.listdir(".")

# for file in files:
#     print(file)


# os.rename("developers.txt", "teams.txt")

# current_directory = os.getcwd();
# print("current",current_directory)

# if os.path.exists("teams.txt"):
#     os.remove("teams.txt")
#     print("file deleted successfully")   
# else:
#     print("file does not exist")    


# if os.path.exists("ai_engineer"):
#     os.rmdir("ai_engineer")
#     print("Directory removed successfully")
# else:
#     print("Directory does not exist")    

# if not os.path.exists("ai_engineer"):
#     os.mkdir("ai_engineer")
#     print("Directory created successfully")
# else:
#     os.rmdir("ai_engineer")
#     print("Directory removed successfully")    


# if not os.path.exists("practice"): 
#     os.mkdir("practice")

# if not os.path.exists("practice/backend"):
#     os.mkdir("practice/backend")
#     print("Backend directory created successfully")

# os.mkdir("practice/backend/python")

# os.rmdir("practice/backend/python")
# os.rmdir("practice/backend")
# os.rmdir("practice")    


# os.makedirs("practice/backend/python", exist_ok=True)

# os.makedirs("company/department/development", exist_ok=True)

# for root, dirs, files in os.walk("."):
#     print("Current Directory:", root)
#     print("Subdirectories:", dirs)
#     print("Files:", files)
#     print("-----------------------------")


# for root, dirs, files in os.walk("."):
#     for file in files:
#         if file.endswith(".json"):
#             print("JSON file:", file)

# shutil.copy("developers.json", "backup_developers.json")
# shutil.copy2("developers.json", "backup2_developers.json")

# print("Original", time.ctime(os.path.getmtime("developers.json")))
# print("Copy", time.ctime(os.path.getmtime("backup_developers.json")))
# print("Copy2", time.ctime(os.path.getmtime("backup2_developers.json")))


# os.mkdir("practice_copy")

# with open("practice_copy/developers.txt", "a") as file:
#     file.write("Elon Musk\n")
#     file.write("Mark Zuckerberg\n")
#     file.write("Sam Altman\n")

# with open("practice_copy/engineers.txt", "a") as file:
#     file.write("Abhishek Tiwari\n")
#     file.write("Rajdip Sinha\n")
#     file.write("Rishav Sharma\n")

# os.mkdir("practice_copy/backend")

# with open("practice_copy/backend/backend_engineers.txt", "a") as file:
#     file.write("Brijesh\n")
#     file.write("Bikas\n")
#     file.write("Naman\n")


# shutil.copytree("practice_copy", "practice_copy_backup")

# shutil.move("developers.json", "practice_copy/developers.json")
# shutil.move("practice_copy", "ai_engineer")



# os.mkdir("file_storage")
# shutil.move("ai_engineer/practice_copy/developers.json", "file_storage/developers.json")
# if os.path.exists("ai_engineer/practice_copy/developers.json"):
#      print(False)

# elif os.path.exists("file_storage/developers.json"):
#      print(True)

# shutil.rmtree("ai_engineer")
file = Path("company/backend/python/developers.json")
# file = Path("file_storage/developers.json")
file2 = Path("practice")

# print(file.exists())
# print(file.is_file())

# print(file2.exists())
# print(file2.is_file())

# print(file)
# print(type(file))

# print(file.name)
# print(file.stem)
# print(file.suffix)
# print(file.parent)


folder = Path("employee_management")
folder.mkdir(parents=True, exist_ok=True)

# print(folder.exists())
# print(folder.is_dir())

# for item in folder.iterdir():
#     print(item)


# with open("employee_management/employees.txt", "a") as file:
#     file.write("Abhishek Tiwari")

# with open("employee_management/department.txt", "a") as file:
#     file.write("Engineering")    

# folder_path = Path("employee_management/HR")
# folder_path.mkdir(parents=True, exist_ok=True)

# for item in folder.iterdir():
#     print(item)
#     print("is directory",item.is_dir())
#     print("is file",item.is_file())

# file = Path("employee_management/employees.txt")
# print(file.read_text())

# file.write_text("Rajdip Sinha\nRishav Sharma")
# print(file.read_text())

# file_path = Path("employee_management/backend_developers.txt")
# with file_path.open("a") as file:
#     file.write("\nRahul")
# print(file_path.read_text())    

# folder = Path("exception_handling")
# folder.mkdir()