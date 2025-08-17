import os
import bcrypt
from stegano import lsb
import shutil
from pathlib import Path
from cryptography.fernet import Fernet
import base64
import hashlib

CONFIG_FILE = "config.dat"
DB_FILE = "password_manager.db"
MAX_ATTEMPTS = 5

def is_first_time():        #? display user guide
    if not os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'w') as f:
            f.write('This file is lowkey important')
        return True
    return False


def hash_pswd(password: str) -> str:
    useless_salt = b'$2b$12$C6UzMDM.H6dfI/f/IKcHe.'
    hx_pass = bcrypt.hashpw(password.encode('utf-8'), useless_salt)
    return hx_pass.decode('utf-8')


def key_from_hash(hash_string: str) -> bytes:

    k = hashlib.sha256(hash_string.encode()).digest()
    return base64.urlsafe_b64encode(k)


def encrypt_data(plaintext: str, master_password: str) -> str:
    hx = hash_pswd(master_password)      
    key = key_from_hash(hx)              #? for fernet-compatible key
    f = Fernet(key)
    token = f.encrypt(plaintext.encode())
    return token.decode()


def decrypt_data(token: str, master_password: str) -> str:
    hx = hash_pswd(master_password)      #! must use exact same password
    key = key_from_hash(hx)
    f = Fernet(key)
    plaintext = f.decrypt(token.encode()).decode()
    return plaintext


def steg_fn(username: str, pswd: str, name: str, master_password: str):
    fldr = "Shrek's Swamp"
    if not os.path.exists(fldr):
        os.mkdir(fldr)
    else: print("folder creation error")

    source_img = Path("shrek.png")
    # desti = Path(fldr)

    # shutil.copy(source_img, desti)
    # os.rename("Shrek's Swamp/shrek.png", f"Shrek's Swamp/{name}.png")
    # shutil.copy("Shrek's Swamp/shrek.png", f"Shrek's Swamp/{name}.png")
    # os.remove("Shrek's Swamp/shrek.png")

    hide = encrypt_data(f"{username} ----- {pswd}", master_password)
    lsb.hide(source_img, hide).save(f"{fldr}/{name}.png")


#######################################################################################


def list_pass():            #* is working
    with os.scandir("Shrek's Swamp") as entries:
        file_name = [entry.name for entry in entries if entry.is_file()]
        print(file_name)


# def read_pass():
    # attempts = 0
    # access = False
        
    # while attempts < MAX_ATTEMPTS:
    #     logpass = input("Enter the master password to enter the vault: ")

    #     if access == True:
    #         print("Login Successful")
    #         break

    #     else:
    #         attempts += 1
    #         if attempts >= MAX_ATTEMPTS:
    #             print("Too many failed attempts. Database will be now deleted")
    #             os.remove("Shrek's Swamp")
    #         else:
    #             print(f"Incorrect password, you have {MAX_ATTEMPTS - attempts} tries left")

    # decrypt_data()


# def add_entry():
#     #todo: fix varying master password
#     print("Using the same master password is recommended for ease of use")
#     name_of_app = input(str("Enter the name of the application: "))
#     user_name = input(str("Enter the username / email address: "))
#     pass_word = input(str("Enter the password for the application: "))
#     steg_pass(pass_word, name_of_app, user_name)


# def main():
#     firstrun = is_first_time()
#     if firstrun:
#         print("Is this your first time using the shrek password manager?")
#         print("Yes(1) , No(2)")
#         new_user = input(int("==> "))
        
#         print("Remember the master password, without it you will not be able to access the vault")
#         setpass = input("Enter the master password: ")
        

#     if not firstrun:
#         command = input(int("Would you like to list passwords stored(1) ; add a new entry(2)"))


def create_test():
    masterpass_test = "hello"
    username_test = "aloo"
    name_test = "nameworks"
    password_test = "gabru"

    steg_fn(username_test, password_test, name_test, masterpass_test)

# create_test()

def read_test():
    masterpass_test = "hello"
    hidden = lsb.reveal("Shrek's Swamp/nameworks.png")

    print(decrypt_data(hidden, masterpass_test))

# read_test()
