from datetime import date

def calculate_birthday(birthday : date, today : date) -> int:
    age = today.year - birthday.year - ((today.month, today.day) < (birthday.month, birthday.day))
    return age

def is_birthday(birthday : date ,today : date) -> bool:
    return (today.month, today.day) == (birthday.month, birthday.day)
