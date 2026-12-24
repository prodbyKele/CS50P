# The whole code (not including the rest of the functions) should be packed into the main function
def main():
    name = input("What's your name? ")
    hello(name)

def hello(to = "everyone"): 
    print(f"Hello {to} :)")

# Here main() calls the main function which takes an input from the user and then calls the hello() function
# and passes it the value of "name" which the user provided. Then it prints the string with the value
# that was received.
main()