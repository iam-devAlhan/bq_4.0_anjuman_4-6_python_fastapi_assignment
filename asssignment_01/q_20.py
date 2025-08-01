import re

username = input("Enter username: ")
password = input("Enter password: ")

one_special = re.search(r'[^a-zA-Z0-9]', password)
one_num = re.search(r'\d', password)

match_ch = False
if one_special and one_num:
    match_ch = True

if len(username) >= 5 and match_ch:
    print("Access Granted")
else:
    print("Access Denied, password must contain atleast one special and one number or username is is long than 5 characters")


