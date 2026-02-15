import re

def identify_hash(hash_value):
    length = len(hash_value)

    if re.fullmatch(r"[a-fA-F0-9]{32}", hash_value):
        return "MD5 or NTLM"
    elif re.fullmatch(r"[a-fA-F0-9]{40}", hash_value):
        return "SHA-1"
    elif re.fullmatch(r"[a-fA-F0-9]{64}", hash_value):
        return "SHA-256"
    elif re.fullmatch(r"[a-fA-F0-9]{128}", hash_value):
        return "SHA-512"
    elif hash_value.startswith("$2a$") or hash_value.startswith("$2y$"):
        return "bcrypt"
    else:
        return "Unknown hash type"

hash_input = input("Enter hash: ")
print("Possible hash type:", identify_hash(hash_input))
