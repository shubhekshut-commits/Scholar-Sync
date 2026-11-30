import json, os, hashlib, secrets, hmac
DATA_FILE = os.path.join("data", "users.json")

def _read():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {}

def _write(data):
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def _hash(password, salt):
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()

def register_user(username, display_name, password):
    if not 3 <= len(username) <= 15:
        return False, "Username must be 3–15 characters."
    if not display_name:
        return False, "Please enter your display name."
    if len(password) < 6 or not any(c.isdigit() for c in password):
        return False, "Password must be at least 6 characters and include a digit."
    users = _read()
    if username in users:
        return False, "That username is already taken."
    salt = secrets.token_hex(16)
    users[username] = {"display_name": display_name, "salt": salt,
                       "password_hash": _hash(password, salt)}
    _write(users)
    return True, "Account created."

def authenticate_user(username, password):
    user = _read().get(username)
    if not user:
        return None
    candidate = _hash(password, user["salt"])
    return user if hmac.compare_digest(candidate, user["password_hash"]) else None
