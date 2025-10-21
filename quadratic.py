import math # library for math functions
import stdio # library for printing output
import sys # library for comand-line arguments 


a = float(sys.argv[1]) # read first number
b = float(sys.argv[2]) # read second number
c = float(sys.argv[3]) # read third number


if a == 0: # check if a is 0
    stdio.writeln("Value of a must not be 0") # print error

else:
    discriminant = b**2 - 4*a*c # find discriminant
    
    if discriminant < 0:  # check if discriminant is negative
        stdio.writeln("Value of discriminant must not be negative") # print error
    
    else:
        sqrt_discriminant = math.sqrt(discriminant) #calcultes square root of discriminant

        root1 = (-b + sqrt_discriminant) / (2*a) # first root
        root2 = (-b - sqrt_discriminant) / (2*a)  # second root
        stdio.writeln(f"{root1} {root2}") # print both roots



