
# log in 
# sign up
#

Usernames = []
Passwords = []
user_credentials = []

def main():
    print ("Welcome to Downtown Library.")


    while True:
        print ("1. Create an account")
        print("2. Login")
        print("3. Exit.")
        response1 = input()
        if response1.isdigit():
            response1 = int(response1)

        if response1 ==1:
            signup()
        elif response1 ==2:
            login()
        elif response1 ==3: 
            print("Goodbye.")
            break
        else:
            print("Invalid option.")
            break




def signup():
    global user_credentials
    new_username = input ("Username: ")
    if new_username in Usernames:
        print("Username already exist. Try logging in. ")
        
    else:
        new_password = input("Password: ")
        confirmed_password = input("Confirm Password: ")
        if new_password == confirmed_password:
            Usernames.append(new_username)
            Passwords.append(new_password)
            user_credentials = list(zip(Usernames, Passwords))
            
        else:
            print("invalid password try again.")

def login():
    username = input("Username: ")
    password = input("Password: ")
    
    if (username, password) in user_credentials :
        print("login succesful.")
    else:
        print("invalid username or password.")


main()