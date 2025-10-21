import stdio # imports library for output 
import sys  # library for comand-line arguments 


n = int(sys.argv[1]) # intakes comand line

f = 1 # 0! = 1

for i in range(1, n+1): #calculates factorial
    f = f * i

stdio.writeln(f) #prints result