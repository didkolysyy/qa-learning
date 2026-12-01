def get_int(prompt = "What's your number? "):
    while True:
        try:
            n = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
        else:
            return n

def is_even(n):
    return n % 2 == 0