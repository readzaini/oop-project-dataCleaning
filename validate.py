def validate(num,options):
    if not int(num):
        print('invalid input type')
        return False
    elif num <= 0 or num > len(options):
        print('Out of range')
        return False
    return num

    