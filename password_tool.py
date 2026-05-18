import random

charachters = ("a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z",1,2,3,4,5,6,7,8,9,0)
lowercharachters = ("a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z")
uppercharachters = ("A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z")
numbers = ("1","2","3","4","5","6","7","8","9","0")
special = ("!", "@", "#", "$", "%", "^", "&", "*","-", "_")
def genPass():
    password = []
    try:
        usenum = int(input("if you want the password to contain numbers press 1, if no press 0: "))
        useupper = int(input("if you want the password to contain uppercase letters press 1, if no press 0: "))
        uselower = int(input("if you want the password to contain lowercase letters press 1, if no press 0: "))
        useSpecial = int(input("if you want the password to contain special press 1, if no press 0: "))
        inputnum = int(input("enter the length of desired password: "))

    except ValueError:
        print("Please enter only numbers.")
        return
    usecharachters = ()
    if usenum == 1:
        usecharachters += numbers
    if useupper == 1:
        usecharachters += uppercharachters
    if uselower == 1:
        usecharachters += lowercharachters
    if useSpecial == 1:
        usecharachters += special
    if usenum == 0 and useupper == 0 and uselower == 0 and useSpecial == 0: 
        print("You must choose at least one option") 
        return
    for i in range(inputnum):
      charachter = random.choice(usecharachters)
      password.append(charachter)

    finalPass = "".join(map(str, password))
    print(finalPass)

def passwordStrength():
    password = input("please enter password here:")
    hasUpper = False
    hasLower = False
    hasNumber = False
    hasSpecial = False
    special =  ("!", "@", "#", "$", "%", "^", "&", "*","-", "_")
    for x in password:
        if x.isupper():
            hasUpper = True
        elif x.islower():
            hasLower = True
        elif x.isdigit():
            hasNumber = True
        elif x in special:
            hasSpecial = True
    score = 0
    if len(password) < 8:
        print("password lenth is small")
    if hasUpper:
        score += 1
    if hasLower:
        score += 1
    if hasNumber:
        score += 1
    if hasSpecial:
        score += 1

    if score <= 3 or len(password) < 8:
        print("Strength: weak")
        print("Suggestions to improve:")
        if not hasUpper: print("Add uppercase letters")
        if not hasLower: print("Add lowercase letters")
        if not hasNumber: print("Add numbers")
        if not hasSpecial: print("Add special characters")
        if len(password) < 8: print("Make it at least 8 characters long")
    else:
        print("Strength: strong")
while True:
    print("\nPassword Tool")
    print("1. Generate Password")
    print("2. Check Password Strength")
    print("3. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        genPass()

    elif choice == "2":
        passwordStrength()

    elif choice == "3":
        break

    else:
        print("Invalid choice. Please try again.")



   