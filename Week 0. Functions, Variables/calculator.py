x = float(input("What's x? "))
y = float(input("What's y? "))

# z = round(x + y)

z = x / y


# -- When reading [] as a parameter of a function, that means OPTIONAL.
# print(f"{z:,}")
# -- :, were used to format the output with a , every 3 digits.

print(f"{z:.2f}")
# -- :.2f were used to format to only 2 decimals