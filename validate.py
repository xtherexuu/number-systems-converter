def validate(number, validate):
    if len(number):
        if set(number.upper()).issubset(validate):
            return True
        else:
            return "Please enter the number in correct format."
    else:
        return "Please enter the number."
