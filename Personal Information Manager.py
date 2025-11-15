class PersonalInformationManager:
    def __init__(self, name, age, city, hobbies):
        self.name = name
        self.age = age
        self.city = city
        self.hobbies = hobbies

    def display_info(self):
        print("\n" + "-" * 50)
        print("        PERSONAL INFORMATION MANAGER")
        print("-" * 50)
        print(f"Name     : {self.name}")
        print(f"Age      : {self.age}")
        print(f"City     : {self.city}")
        print(f"Hobbies  : {', '.join(self.hobbies)}")
        print("-" * 50)

# --- Example usage ---
name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")
hobbies = input("Enter your hobbies (comma-separated): ").split(",")

# Clean extra spaces
hobbies = [h.strip() for h in hobbies]

pim = PersonalInformationManager(name, age, city, hobbies)
pim.display_info()
