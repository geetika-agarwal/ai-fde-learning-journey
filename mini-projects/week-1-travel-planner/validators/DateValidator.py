from datetime import datetime

def is_valid_date(date):
    try:
        datetime.strptime(date, '%d-%m-%Y')
        return True
    except ValueError:
        return False

def is_greater_date(end_date, start_date):
    end_date = datetime.strptime(end_date, '%d-%m-%Y')
    start_date = datetime.strptime(start_date, '%d-%m-%Y')

    if (end_date - start_date).days < 0:
        return False

    return True