def validate_name(name):

    name = name.strip()

    if len(name) < 2:
        return False

    for i, char in enumerate(name):
        if not char.isalpha():
            if char not in " -'":
                return Flase

            if i == 0 or i == len(name) - 1:
                return False

            if name[i - 1] in " -'" or name[i+1] in " -'":
                return False
            
    return True

    # return bool(name.strip())

def validate_password(password):
    
    return(len(password) >= 8 and any(char.isupper() for char in password) and any(char.islower() for char in password) and any(char.isdigit() for char in password) and any(not char.isalnum() for char in password) and not any(char.isspace() for char in password))

    # return password.isdigit() and len(password) == 4

def validate_amount(amount):
    return amount > 0

def validate_account_number(account_number):
    return account_number.isdigit() and len(account_number) == 8

def validate_years(years):
    return years.isdigit() and int(years) > 0