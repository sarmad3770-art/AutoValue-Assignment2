import hashlib
import hmac
import re
import secrets
from database import get_connection

ITERATIONS = 260_000


def hash_password(password: str, salt: bytes | None = None):
    salt = salt or secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    return digest.hex(), salt.hex()


def create_user(name: str, email: str, password: str):
    name = name.strip()
    email = email.strip().lower()
    if len(name) < 2:
        return False, "Please enter your name (at least 2 characters)."
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
        return False, "Please enter a valid email address."
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    password_hash, salt = hash_password(password)
    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO users (name, email, password_hash, salt) VALUES (?, ?, ?, ?)",
                (name, email, password_hash, salt),
            )
            conn.commit()
        return True, "Account created successfully."
    except Exception as exc:
        if "UNIQUE constraint failed" in str(exc):
            return False, "An account with this email already exists."
        return False, "Could not create account. Please try again."


def verify_user(email: str, password: str):
    email = email.strip().lower()
    if not email or not password:
        return False, "Enter both email and password.", None
    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, name, email, password_hash, salt FROM users WHERE email = ?",
            (email,),
        ).fetchone()
    if row is None:
        return False, "Email or password is incorrect.", None
    candidate, _ = hash_password(password, bytes.fromhex(row["salt"]))
    if not hmac.compare_digest(candidate, row["password_hash"]):
        return False, "Email or password is incorrect.", None
    return True, "Login successful.", {"id": row["id"], "name": row["name"], "email": row["email"]}
