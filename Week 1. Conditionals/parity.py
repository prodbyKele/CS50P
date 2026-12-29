def main():
    x = int(input("Insert your number: "))

    if is_even(x):
        print(f"{x} is Even")
    else:
        print(f'{x} is Odd')

def is_even(n):    
    # if n % 2 == 0:
    #     return True
    # else:
    #     return False

    # Elegant way
    # return True if n % 2 == 0 else False

    # Even more elegant way
    return n % 2 == 0

main()