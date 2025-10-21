import stdio # imports library for output 
import sys  # library for comand-line arguments 


n = int(sys.argv[1]) # intakes comand line

if n == 0: #check if and prints first fobanaci number
    stdio.writeln(0)
elif n == 1: #check if and prints first fobanaci number
    stdio.writeln(1)

a = 0 # baked in first number of fib sequence
b = 1 # baked in second number of fib sequence

for i in range(2, n + 1): #calculate fibonacci seq
    c = a + b 
    a = b
    b = c

stdio.writeln(b) #print fib seq