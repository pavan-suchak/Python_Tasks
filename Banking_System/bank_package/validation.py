def validate_name(name):
    return bool(name.strip())

def validate_password(password):
    return password.isdigit() and len(password) == 4

def validate_amount(amount):
    return amount > 0

def validate_account_number(account_number):
    return account_number.isdigit() and len(account_number) == 8

def validate_years(years):
    return years.isdigit() and int(years) > 0