from pwdlib import PasswordHash


password_hash = PasswordHash.recommended()   #creates a password hasher using a recommended configuration


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(             # Why don't we encrypt passwords? 
    plain_password: str,         #-->We don't normally want reversible encryption for passwords.
    hashed_password: str
) -> bool:
    return password_hash.verify(
        plain_password,
        hashed_password
    )