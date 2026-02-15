# week 1 Internship - Day 1
# Improved Python Interaction Program

def get_name():
    while True:
        name = input("What is your name? ").strip()
        if name:
            return name
        else:
            print("Name cannot be empty. Please try again!")

def get_age():
    while True:
        age = input("What is your age? ").strip()
        if age.isdigit():
            return age
        else:
            print("Enter a valid number for your age.")

def get_hobby():
    while True:
        hobby = input("What is your favourite hobby? ").strip()
        if hobby :
            return hobby
        else:
            print("Hobby cannot be empty. Please try again!")

def main():
    print("✨ Welcome to my Data Science Internship ☺️\n")
   
    name = get_name()
    age = get_age()
    hobby = get_hobby()
   
    print("\n----------------------------------\n")
    print(f"🎉 Welcome {name}! 🎉")
    print(f"You are {age} years old.")
    print(f"You love {hobby}.")

    print("\nKeep learning and keep growing 🚀")
    print("Thank you for trying my python program ☺️")

main()