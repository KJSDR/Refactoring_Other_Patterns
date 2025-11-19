# by Kami Bigdely 
# Replace magic numbers with named constanst

COULOMB_CONSTANT = 8.9875517923e9
EXPONENT_FOR_DISTANCE = 2
EVEN_NUMBER_DIVISOR = 2
EVEN_NUMBER_REMAINDER = 0

# First Section
# Given two point charges, calcualte the electric force exerted on them.
q1 = int(input('Enter a value of charge q1: '))
q2 = int(input('Enter a value of charge q2: '))
distance = int(input("Enter the distance be10tween two charges: "))
force = COULOMB_CONSTANT * q1 * q2 / (distance ** EXPONENT_FOR_DISTANCE)
print ("Electric Force between q1 and q2 is: ", force, "Newton")
# Second Section
num = int(input('Enter an integer number: '))
if num % EVEN_NUMBER_DIVISOR == EVEN_NUMBER_REMAINDER:
    print(num, "is an even number.")
else:
    print(num, "is an odd number.")