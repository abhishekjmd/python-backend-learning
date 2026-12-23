class Developer:
    def __init__(self, name, experience, skills):
        self.name = name
        self.experience = experience
        self.skills = skills

    def introduce(self):
        skills = ", ".join(self.skills)
        print(f"{self.name} knows: {skills}")

    def is_senior(self):
        return self.experience >= 2


def find_developer(developers, name):
    for developer in developers:
        if developer.name == name:
            print(
                f"Found: {developer.name} | "
                f"Skills: {', '.join(developer.skills)} | "
                f"Experience: {developer.experience} years"
            )
            return
    
    print(f"Developer {name} not found")


def add_developer(developers, developer):
    developers.append(developer)
    print(f"Developer {developer.name} added successfully.")


def remove_developer(developers, name):
    for developer in developers: 
        if developer.name == name:
            developers.remove(developer)
            print(f"developer {name} removed successfully")
            return
    print("developer not found")

def update_developer(developers, name, experience):
    for developer in developers:
        if developer.name == name:
           developer.experience = experience
           return "experience updated successfully"
    print("developer not found")

developers = []

developer1 = Developer(
    "Abhishek",
    2,
    ["React", "React Native", "Python"]
)

developer2 = Developer(
    "Rahul",
    1,
    ["Java", "Spring Boot"]
)

developer3 = Developer("Priya", 3, ["Python", "FastAPI", "PostgreSql"])

developers.append(developer1)
developers.append(developer2)
# add_developer(developers, developer3)
# remove_developer(developers, "Rahul")
# update_developer(developers, "Priya", 2)
# for developer in developers:
    # developer.introduce()

# find_developer(developers, "Priya")


while True:
    print("\n1. Add Developer")
    print("2. Find Developer")
    print("3 Update Developer")
    print("4 Remove Developer")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "5":
        print("GoodBye!")
        break
    elif choice == "2":
        name = input("Enter developer name: ")
        find_developer(developers, name)
    elif choice == "3":
        name = input("Enter developer name: ")
        experience = int(input("Enter new experience: "))
        update_developer(developers, name, experience)
    elif choice == "4":
        name = input("Enter developer name: ")
        remove_developer(developers, name)
    elif choice == "1":
        name = input("Enter developer name: ")
        experience = int(input("Enter developer experience: "))
        skills = input("Enter developer skills ").split(",")
        new_developer = Developer(name, experience, skills)
        add_developer(developers, new_developer)
