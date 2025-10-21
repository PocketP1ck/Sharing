import stdio # imports library for output
import sys # library for comand-line arguments 

k = int(sys.argv[1]) # intakes comand line
c = float(sys.argv[2]) # intakes comand line
epsilon = float(sys.argv[3]) # intakes comand line

t = c #initial gues

while abs(t**k - c) > epsilon: # Keep improving guess until t^k is close enough to c
    t = ((k - 1) * t + c / (t**(k - 1))) / k

stdio.writeln(t) # Print the result