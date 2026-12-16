from config import PASSWORD_MAX_LENGTH, PASSWORD_MIN_LENGTH, SALT_BYTES, MAX_LOGIN_ATTEMPTS, LOCKOUT_SECONDS, USERNAME_MAX_LENGTH, USERNAME_MIN_LENGTH
import hashlib
import os
import time




def hashPassword(password):
    salt = os.urandom(SALT_BYTES).hex()
    hashed = hashlib.sha256((salt + password).encode()).hexdigest()
    return salt + "$" + hashed


def checkPassword(password, storedHash):
    salt, hashed = storedHash.split("$")
    newHash = hashlib.sha256((salt + password).encode()).hexdigest()
    return newHash == hashed


def validateUsername(username):
    if not username:
        return "Username cannot be empty."

    if len(username) < USERNAME_MIN_LENGTH or len(username) > USERNAME_MAX_LENGTH:
        return f"Username must be {USERNAME_MIN_LENGTH}-{USERNAME_MAX_LENGTH} characters."

    if not username.replace("_", "").isalnum():
        return "Username can only contain letters, numbers and _."

    return None


def validatePassword(password):
    if not password:
        return "Password cannot be empty."

    if len(password) < PASSWORD_MIN_LENGTH or len(password) > PASSWORD_MAX_LENGTH:
        return f"Password must be {PASSWORD_MIN_LENGTH}-{PASSWORD_MAX_LENGTH} characters."

    if not any(char.isalpha() for char in password):
        return "Password must contain a letter."

    if not any(char.isdigit() for char in password):
        return "Password must contain a number."

    return None


class AuthService:

    def __init__(self, database):
        self.database = database

    def login(self, username, password):
        username = username.strip()

        if not username or not password:
            return None, "Please fill in both fields."

        if validateUsername(username):
            return None, "Invalid username or password."

        user = self.database.getUserByUsername(username)

        if user is None:
            return None, "Invalid username or password."

        if user["LockedUntil"] is not None and user["LockedUntil"] > time.time():
            remaining = int(user["LockedUntil"] - time.time()) + 1
            return None, f"Too many attempts. Try again in {remaining}s."

        if checkPassword(password, user["PasswordHash"]):
            self.database.resetFailedLogins(user["UserID"])
            user = self.database.getUserById(user["UserID"])
            return user, f"Welcome, {user['FirstName']}!"

        attempts = user["FailedAttempts"] + 1

        if attempts >= MAX_LOGIN_ATTEMPTS:
            self.database.lockUser(
                user["UserID"],
                time.time() + LOCKOUT_SECONDS
            )
            return None, f"Too many attempts. Locked for {LOCKOUT_SECONDS}s."

        self.database.recordFailedLogin(user["UserID"])
        return None, "Invalid username or password."
