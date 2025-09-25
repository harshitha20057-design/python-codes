#example for int data type
val1= int(input("Enter val1:"))
val2= int(input("Enter val2:"))
print("val1 + val2=",val1 + val2) #Addition
print("val1 - val2=",val1 - val2) #Subtraction
print("val1 / val2=",val1 / val2) #Division
print("val1 * val2=",val1 * val2) #Multiplication


# Example for string data type
# Concentration of two strings
first_name = input("Enter first name:")
last_name = input("Enter last name:")
print("Full name:", first_name + last_name)

#String Repetition
print("Repeated name:", first_name *3)

#String Slicing
print("Sliced name (first 2 chars):",first_name[:2])

#String length
print("Length of string:",len(first_name))

#String conversion
print("String to upper case:",first_name.upper())
print("String to lower case:",first_name.lower())

#Swap case
print("String swap case:",last_name.swapcase())
