
def find_acronym():
    choice = input("What acronym do you want to find?\n")

    found = False

    try:
        with open('acronym.txt') as file:
            for line in file:
                if choice in line:
                    print(line)
                    found = True
                    break
            
        if not found:
            print(f"Acronym {choice} not found")

    except FileNotFoundError as e:
        print("File not found.")


def add_acronym():
    acronym = input("What acronym do you want to add?\n")
    description =  input("What is the description?\n")
    with open("acronym.txt","a") as file:
        file.write(acronym + " - " + description + "\n")
    
def main():
    action = input("Type A for adding acronym and F for finding acronym\n")

    if action == "A":
        add_acronym()
    elif action == "F":
        find_acronym();
    
main()

