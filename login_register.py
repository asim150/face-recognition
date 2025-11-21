import tkinter as tk
from tkinter import messagebox, Toplevel
from PIL import Image, ImageTk
import mysql.connector
from main import Face_Recognition_System

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    username="root",
    password="Asimrock9919@",
    database="user_db"
)
cursor = db.cursor()

# Main App Window
root = tk.Tk()
root.title("Login & Registration")
root.attributes("-fullscreen", True)

# Exit fullscreen on ESC
def close_fullscreen(event=None):
    root.attributes("-fullscreen", False)
root.bind("<Escape>", close_fullscreen)

# Background Image
bg_image = Image.open(r"C:\Users\Asm\OneDrive\Desktop\Face_recongnization_system\image\login 3.jpg")
bg_image = bg_image.resize((1450, 1000), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(relwidth=1, relheight=1)

# Login Function
def login():
    username = entry_username.get()
    password = entry_password.get()
    cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
    result = cursor.fetchone()
    if result:
        messagebox.showinfo("Success", f"Welcome, {username}!")
        new_window = Toplevel(root)
        Face_Recognition_System(new_window)
    else:
        messagebox.showerror("Error", "Invalid username or password.")

# Register Form
def open_register_form():
    register_win = Toplevel(root)
    register_win.title("New User Registration")
    register_win.geometry("400x350")

    def register_user():
        username = username_entry.get()
        password = password_entry.get()
        email = email_entry.get()
        phone = phone_entry.get()

        if not all([username, password, email, phone]):
            messagebox.showerror("Error", "All fields are required", parent=register_win)
            return

        try:
            cursor.execute("INSERT INTO users (username, password, email, phone) VALUES (%s, %s, %s, %s)",
                           (username, password, email, phone))
            db.commit()
            messagebox.showinfo("Success", "User Registered Successfully", parent=register_win)
            register_win.destroy()
        except mysql.connector.errors.IntegrityError:
            messagebox.showerror("Error", "Username or Email already exists", parent=register_win)

    # Register Form Fields
    tk.Label(register_win, text="Username").pack(pady=5)
    username_entry = tk.Entry(register_win)
    username_entry.pack()

    tk.Label(register_win, text="Password").pack(pady=5)
    password_entry = tk.Entry(register_win, show="*")
    password_entry.pack()

    tk.Label(register_win, text="Email").pack(pady=5)
    email_entry = tk.Entry(register_win)
    email_entry.pack()

    tk.Label(register_win, text="Phone").pack(pady=5)
    phone_entry = tk.Entry(register_win)
    phone_entry.pack()

    tk.Button(register_win, text="Register", bg="blue", fg="white", command=register_user).pack(pady=10)

# Login Frame
form_frame = tk.Frame(root, bg='white', bd=5)
form_frame.place(relx=0.5, rely=0.5, anchor='center')

tk.Label(form_frame, text="Username", bg="white", font=("Arial", 12)).pack(pady=5)
entry_username = tk.Entry(form_frame, font=("Arial", 12))
entry_username.pack(pady=5)

tk.Label(form_frame, text="Password", bg="white", font=("Arial", 12)).pack(pady=5)
entry_password = tk.Entry(form_frame, show="*", font=("Arial", 12))
entry_password.pack(pady=5)

tk.Button(form_frame, text="Login", width=15, bg="green", fg="white", font=("Arial", 12), command=login).pack(pady=10)
tk.Button(form_frame, text="New User? Register", width=15, bg="blue", fg="white", font=("Arial", 12), command=open_register_form).pack(pady=5)

root.mainloop()
