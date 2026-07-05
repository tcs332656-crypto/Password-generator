import random
characters = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z","a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","0","1","2","3","4","5","6","7","8","9","!","@","#","$","%","^","&","*"]
#Here is a list of all the characters to choose from while making the password
print("Welcome to the password generator!")
#This welcomes the user
def generate_password(length):
    password = ""
    #Creates a password that is empty at first
    for _ in range(length):
        #To run the loop according to the length of the password user wants
        password = password + random.choice(characters)
        #Adds the random characters one by one in empty password

    return password
    #This will return the final password

    
length = int(input("How many characters would you like to have in your password :"))
password = generate_password(length)
#To call the function
print("Here is your password : ",password)
#Gives final password

uppercase = False
lowercase = False
number = False
symbol = False
for character in password:
    if character.isupper():
        uppercase = True
    elif character.islower():
        lowercase = True
    elif character.isdigit():
        number = True
    else:
        symbol = True
if uppercase == True and lowercase == True and number == True and symbol == True and length >= 8 :
    #If the password has all uppercase,lowercase,numbers,symbols and more than 6 characters only then its strong
    print("Your password is = strong")
else:
    print("Your pasword is = weak")
    if uppercase == False :
        print("-Your password should contain uppercase alphabets")
    if lowercase == False:
        print("-Your password should contain lowercase alphabets")
    if number == False:
        print("-Your password should contain numbers")
    if symbol == False:
        print("-Your password should contain symbols")
    if  length < 8:
        print("-Your password should atleat have 8 characters")

