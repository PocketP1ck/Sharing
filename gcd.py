import stdio # imports library for output
import sys # library for comand-line arguments 

p = int(sys.argv[1]) # intakes first int
q = int(sys.argv[2]) #intakes second int

while q != 0: #loops until q is not 0
    remainder = p % q     # find remainder
    p = q                 # move p into q 
    q = remainder         # move remainder into q

stdio.writeln(p) #print GCD