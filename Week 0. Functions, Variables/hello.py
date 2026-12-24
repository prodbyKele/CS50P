#Ask user for their name
name = input('What\'s your name? ').strip().title() # DOING EVERYTHING ALL AT ONCE

#name = name.strip() #It removes white space from the string.

#name = name.capitalize() #Capitalizes the string

#name = name.title() #Capitalizes each word in the string

#name = name.strip().title() #Remove white space and capitalize each word.

# Split user's name into first name and last name
first, last = name.split(" ")

#Say hello to the user
print(f"Hello, {last}")