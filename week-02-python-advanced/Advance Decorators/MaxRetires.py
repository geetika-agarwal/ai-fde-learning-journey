import random

def retires(max_retries = 2):
    def retries_decorator(fucn):
        def wrapper():
            retry_count = 0
            while retry_count < max_retries:
                try:
                    return fucn()
                except Exception as e:
                    retry_count += 1
                    print(f"Failure Occured: {e}! Retrying ({retry_count}/{max_retries})")

            print("Maxium Retries reached! the function failed!")

        return wrapper
    return retries_decorator

@retires(max_retries=5)
def random_call():
    if random.choice([True, False]):
        raise ValueError("Function failed")
    else:
        print("Function passed")

random_call()


