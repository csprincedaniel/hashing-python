import tkinter as tk
import bcrypt


def validate(password):
    hash = b'$2b$12$uQN9UyZNvoG3i5J0bwRemeARQd6pHdY5ZSxiFTFMikAgdsCbWAcmO'
    #or we could have done.... hash = bcrypt.hashpw(password goes here, bcrypt.gensalt())
    entered_password = bytes(password, encoding='utf-8')
    
    ans = ''
    if bcrypt.checkpw(entered_password, hash):
        ans = 'Login successful'
    else:
        ans = "Incorrect password"
    answer.config(text=ans)
    
    
root = tk.Tk()
root.geometry("300x300")

label = tk.Label(root, text="Enter password")
password_entry = tk.Entry(root,bg="white", fg="black")
button = tk.Button(root, text="validate", command=lambda: validate(password_entry.get()))
answer = tk.Label()

label.pack()
password_entry.pack()
button.pack()
answer.pack()

root.mainloop()