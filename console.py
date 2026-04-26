import bcrypt
import tkinter as tk

password = b"passwordABC"

hashed = bcrypt.hashpw(password, bcrypt.gensalt())

print(hashed)

entered_password = input('Enter password to login: ')
entered_password = bytes(entered_password, encoding='utf-8')


if bcrypt.checkpw(entered_password, hashed):
    print('login successful')
else:
    print("incorrect password")
