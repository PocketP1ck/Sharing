import stdio # library for printing output
import sys # library for comand-line arguments 

t = float(sys.argv[1]) # read temperature
v = float(sys.argv[2]) # read wind speed

if t > 50: # check temperture
    stdio.writeln("Value of t must be <= 50 F") # print error

else:
    if v <= 3:  # check wind speed 
        stdio.writeln("Value of v must be > 3 mph") # print error
    else:
        w = 35.74 + 0.6215*t + (0.4275*t - 35.75) * v**0.16 #calculate wind chill
        stdio.writeln(w) # print wind chill