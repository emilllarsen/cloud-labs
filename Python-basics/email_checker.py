import re
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9]+@[a-zA-z0-9]+\.[a-z]+$'
    return bool(re.match(pattern, email))

print(is_valid_email("emil@ntnu.no"))       # True
print(is_valid_email("test123@gmail.com"))  # True
print(is_valid_email("@ntnu.no"))           # False (nothing before @)
print(is_valid_email("emil@ntnu"))          # False (no dot after @)
print(is_valid_email("emil@@ntnu.no"))      # False (two @)
print(is_valid_email("emil@.no"))           # False (no letters between @ and .)