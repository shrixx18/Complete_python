# #String Case Methods

# str.lower()	    Converts all characters to lowercase
# str.upper()	    Converts all characters to uppercase
# str.capitalize()	Capitalizes the first character
# str.title()	    Capitalizes the first letter of each word
# str.swapcase()	Swaps case: lowercase ↔ uppercase

# #Search & Find

# str.find(sub)	            Returns lowest index of substring (or -1 if not found)
# str.rfind(sub)	        Returns highest index of substring
# str.index(sub)	        Like find() but raises ValueError if not found
# str.rindex(sub)	        Like rfind() but raises ValueError if not found
# str.startswith(prefix)	Checks if string starts with prefix
# str.endswith(suffix)	    Checks if string ends with suffix

# #Modify / Format Strings

# str.replace(old, new)	        Replaces all occurrences of old with new
# str.strip()	                Removes leading and trailing whitespace
# str.lstrip()	                Removes leading whitespace
# str.rstrip()	                Removes trailing whitespace
# str.split(delimiter)	        Splits string into list by delimiter
# str.rsplit(delimiter)	        Splits from the right
# str.splitlines()	            Splits on newline characters
# str.join(iterable)	        Joins elements using the string as separator
# str.format()	                String formatting with placeholders
# f"{var}"	                    f-string formatting (preferred in modern Python)

# #Validation & Checking

# str.isalpha()	Returns True if all characters are letters
# str.isdigit()	Returns True if all characters are digits
# str.isalnum()	Returns True if all characters are letters or digits
# str.isspace()	Returns True if all characters are whitespace
# str.islower()	Returns True if all characters are lowercase
# str.isupper()	Returns True if all characters are uppercase
# str.istitle()	Returns True if string is title-cased

# #Alignment & Padding

# str.center(width)	Centers string in a field of given width
# str.ljust(width)	Left-aligns string in a field of given width
# str.rjust(width)	Right-aligns string in a field of given width
# str.zfill(width)	Pads string with zeros on the left
name = "Aey_Hello!"
print(name[-4:])
print(name[-2:])
print(name[:-1])
print(name[::-1])
