import re


def validate_name(name):
    name_regex = r'^[A-Za-z\'\.-]+(?: [A-Za-z\'\.-]+){1,3}$'
    return bool(re.match(name_regex, name))


def validate_email(email):
    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}(?:\.[a-zA-Z]{2,})?$'
    return bool(re.match(email_regex, email))


def validate_phone(phone):
    # Format:+XXXXXXXXXXXX
    phone_regex = r'^\+[1-9]\d{0,2}(?=(?:\D*\d){6,14}$)([ -]?\d+)*$'
    return bool(re.match(phone_regex, phone))


def validate_age(age):
    return age.isdigit() and 5 < int(age) < 99  # 13 below not
