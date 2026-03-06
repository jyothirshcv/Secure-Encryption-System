import json
import hashlib
import time

USERS_FILE = "users.json"
LOG_FILE = "logs.json"


def load_users():
    try:
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    except:
        return {}


def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def log_event(username, event):
    logs = []
    try:
        with open(LOG_FILE, "r") as f:
            logs = json.load(f)
    except:
        pass

    logs.append({
        "user": username,
        "event": event,
        "time": time.ctime()
    })

    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=4)


def register():
    users = load_users()
    username = input("Enter new username: ")

    if username in users:
        print("❌ User already exists")
        return False

    password = input("Enter password: ")
    users[username] = {
        "password": hash_password(password),
        "created_at": time.ctime()
    }

    save_users(users)
    print("✅ Registration successful")
    return True


def login():
    users = load_users()
    username = input("Username: ")
    password = input("Password: ")

    if username in users and users[username]["password"] == hash_password(password):
        log_event(username, "Login successful")

        # Simple ML-style suspicious login rule
        hour = int(time.strftime("%H"))
        if hour < 5 or hour > 23:
            print("⚠ Suspicious login time detected")

        print("✅ Login successful")
        return username

    print("❌ Invalid credentials")
    return None
