import hashlib

# Hardcoded credentials (BAD PRACTICE)
username = "admin"
password = "Admin@123"

def login(user, pwd):
    if user == username and pwd == password:
        print("Login successful")
    else:
        print("Invalid credentials")

login("admin", "Admin@123")