import time

def measure_time(func):
    def wrapper():
        start = time.time()

        func()

        end = time.time()

        print(f'The {func.__name__} took {(end-start):.2f} time to excute')

    return wrapper

@measure_time
def delay_function():
    time.sleep(2)

delay_function()