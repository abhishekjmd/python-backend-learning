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

    print("Developer not found")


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

developers.append(developer1)
developers.append(developer2)

for developer in developers:
    developer.introduce()

find_developer(developers, "Rahul")