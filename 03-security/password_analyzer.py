from getpass import getpass

print("Welcome to password analyzer. Type a password and I will tell if it is a good password or not.")
pswrd = getpass("Insert your password:")
count = 0

if pswrd == "":
    print("Invalid password.")

    
else:

    if not pswrd.isdigit():
        count += 1
    if not pswrd.isalpha():
        count += 1
    if len(pswrd) >= 8:
        count += 1
        
    if count == 3:
        print("Your password is strong")
    else:
        print("Your password is not so strong")