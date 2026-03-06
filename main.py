import tkinter as tk
from tkinter import messagebox, filedialog
from auth import register, login, log_event
from encryption import encrypt_data, decrypt_data
import os

current_user = None


# ---------------- LOGIN WINDOW ----------------
def login_window():
    global login_screen
    login_screen = tk.Tk()
    login_screen.title("Secure App - Login")
    login_screen.geometry("350x300")

    tk.Label(login_screen, text="Username").pack()
    username_entry = tk.Entry(login_screen)
    username_entry.pack()

    tk.Label(login_screen, text="Password").pack()
    password_entry = tk.Entry(login_screen, show="*")
    password_entry.pack()

    def do_login():
        global current_user
        current_user = login_cli(username_entry.get(), password_entry.get())
        if current_user:
            login_screen.destroy()
            main_menu()

    def do_register():
        register_cli(username_entry.get(), password_entry.get())

    tk.Button(login_screen, text="Login", command=do_login).pack(pady=5)
    tk.Button(login_screen, text="Register", command=do_register).pack()

    login_screen.mainloop()


# ---------------- AUTH HELPERS ----------------
def login_cli(username, password):
    from auth import load_users, hash_password
    users = load_users()

    if username in users and users[username]["password"] == hash_password(password):
        log_event(username, "Login successful (GUI)")
        messagebox.showinfo("Success", "Login Successful")
        return username
    else:
        messagebox.showerror("Error", "Invalid Credentials")
        return None


def register_cli(username, password):
    from auth import load_users, save_users, hash_password
    users = load_users()

    if username in users:
        messagebox.showerror("Error", "User already exists")
        return

    users[username] = {
        "password": hash_password(password)
    }
    save_users(users)
    messagebox.showinfo("Success", "Registration Successful")


# ---------------- MAIN MENU ----------------
def main_menu():
    menu = tk.Tk()
    menu.title("Secure Encryption System")
    menu.geometry("400x400")

    tk.Label(menu, text=f"Welcome {current_user}", font=("Arial", 14)).pack(pady=10)

    tk.Button(menu, text="Encrypt Message", width=25, command=encrypt_message).pack(pady=5)
    tk.Button(menu, text="Decrypt Message", width=25, command=decrypt_message).pack(pady=5)
    tk.Button(menu, text="Encrypt File", width=25, command=encrypt_file).pack(pady=5)
    tk.Button(menu, text="Decrypt File", width=25, command=decrypt_file).pack(pady=5)
    tk.Button(menu, text="View Logs", width=25, command=view_logs).pack(pady=5)
    tk.Button(menu, text="Logout", width=25, command=lambda: logout(menu)).pack(pady=5)

    menu.mainloop()


# ---------------- FEATURES ----------------
def encrypt_message():
    win = tk.Toplevel()
    win.title("Encrypt Message")

    tk.Label(win, text="Message").pack()
    msg = tk.Entry(win, width=40)
    msg.pack()

    tk.Label(win, text="Secret Key").pack()
    key = tk.Entry(win)
    key.pack()

    def process():
        encrypted = encrypt_data(msg.get().encode(), key.get())
        with open("encrypted_files/message.enc", "wb") as f:
            f.write(encrypted)
        log_event(current_user, "Encrypted message (GUI)")
        messagebox.showinfo("Success", "Message Encrypted")

    tk.Button(win, text="Encrypt", command=process).pack(pady=5)


def decrypt_message():
    win = tk.Toplevel()
    win.title("Decrypt Message")

    tk.Label(win, text="Secret Key").pack()
    key = tk.Entry(win)
    key.pack()

    def process():
        with open("encrypted_files/message.enc", "rb") as f:
            encrypted = f.read()
        decrypted = decrypt_data(encrypted, key.get())
        messagebox.showinfo("Decrypted Message", decrypted.decode())
        log_event(current_user, "Decrypted message (GUI)")

    tk.Button(win, text="Decrypt", command=process).pack(pady=5)


def encrypt_file():
    path = filedialog.askopenfilename()
    if not path:
        return

    key = simple_input("Enter Secret Key")
    if not key:
        return

    with open(path, "rb") as f:
        data = f.read()

    encrypted = encrypt_data(data, key)
    filename = os.path.basename(path)

    with open(f"encrypted_files/{filename}.enc", "wb") as f:
        f.write(encrypted)

    log_event(current_user, f"Encrypted file {filename}")
    messagebox.showinfo("Success", "File Encrypted")


def decrypt_file():
    path = filedialog.askopenfilename()
    if not path:
        return

    key = simple_input("Enter Secret Key")
    if not key:
        return

    with open(path, "rb") as f:
        encrypted = f.read()

    decrypted = decrypt_data(encrypted, key)
    filename = os.path.basename(path).replace(".enc", "")

    with open(f"decrypted_files/{filename}", "wb") as f:
        f.write(decrypted)

    log_event(current_user, f"Decrypted file {filename}")
    messagebox.showinfo("Success", "File Decrypted")


def view_logs():
    try:
        with open("logs.json", "r") as f:
            logs = f.read()
        messagebox.showinfo("Logs", logs)
    except:
        messagebox.showerror("Error", "No logs found")


def logout(menu):
    menu.destroy()
    login_window()


# ---------------- UTILITY ----------------
def simple_input(title):
    win = tk.Toplevel()
    win.title(title)
    win.geometry("250x100")

    tk.Label(win, text=title).pack()
    entry = tk.Entry(win)
    entry.pack()

    result = []

    def submit():
        result.append(entry.get())
        win.destroy()

    tk.Button(win, text="OK", command=submit).pack()
    win.wait_window()
    return result[0] if result else None


# ---------------- START APP ----------------
if __name__ == "__main__":
    login_window()
