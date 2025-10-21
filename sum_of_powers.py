import stdio # imports library for output 
import sys # library for comand-line arguments 

n = int(sys.argv[1]) # intakes comand line

k = int(sys.argv[2]) # intakes comand line

total = 0 # set total value to 0 before calculations 

for i in range(1, n+1): #calculates sum of powers 
    total = total + i**k

stdio.writeln(total) #print answer