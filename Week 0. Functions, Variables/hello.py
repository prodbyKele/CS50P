#Ask user for their name
name = input('What\'s your name? ').strip().title() # DOING EVERYTHING ALL AT ONCE

# -- It removes white space from the string.
#name = name.strip() 

# -- Capitalizes the string
#name = name.capitalize() 

# -- Capitalizes the string
#name = name.title() ≈

# -- Remove white space and capitalize each word.
#name = name.strip().title() 

# -- Split user's name into first name and last name
first, last = name.split(" ")

#Say hello to the user
print(f"Hello, {last}")

