password = input('Enter a password: ') 
has_upper = False
has_lower = False
has_digit = False
has_special = False
for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True
    else:
        has_special = True
if len(password) >= 8:
    print('Length is 8 or more: Yes')
else:
    print('Length is 8 or more: No')
print('Has uppercase letter :', has_upper)
print('Has lowercase letter :', has_lower)
print('Has digit            :', has_digit)
print('Has special character:', has_special)
if len(password) >= 8 and has_upper and has_lower and has_digit and has_special:
    print('Password is STRONG. All conditions satisfied.')
else:
    print('Password is WEAK. All conditions are not satisfied.')