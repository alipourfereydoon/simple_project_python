# Choose a number between 1 and 9
# Multiply the chosen number by 2
# Add the answer by 8
# Add the answer to the first number you chose
# Subtract the answer by 2
# Divide the answer by 3
# Subtract the first number you chose from the answer
# Multiply the answer by 4
# The final answer will be 8


first_number= input("please select a number between 1-9 :")
first_number= int(first_number)

number = first_number

# in this section we multiply the first number by 2 
number *= 2

# in this section we add the first number with 8 
number += 8

# in this section add the result eith the first number 

number += first_number

number -= 2 
number /= 3

number -= first_number
number *= 4

print(number)
