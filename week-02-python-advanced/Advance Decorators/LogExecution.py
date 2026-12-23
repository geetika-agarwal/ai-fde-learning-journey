import functools

def log_execution(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Starting execution of {func.__name__}")
        print(func.__doc__)
        result = func(*args, **kwargs)
        print(f"{func.__name__} completed successfully")

        return result
    return wrapper

@log_execution
def calculate_total(a, b):
    '''Adding up two values'''
    return a + b

calculate_total(2, 3)