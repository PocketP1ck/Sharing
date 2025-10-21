import stdio # imports library for output
import stdrandom # imports library for random number generator

r = stdrandom.randint(1, 6) #picks random number

if r == 1: # prints pater of 1
    stdio.writeln("   ")
    stdio.writeln(" * ")
    stdio.writeln("   ")

elif r == 2: # prints pater of 2
    stdio.writeln("*  ")
    stdio.writeln("   ")
    stdio.writeln("  *")

elif r == 3: # prints pater of 3
    stdio.writeln("*  ")
    stdio.writeln(" * ")
    stdio.writeln("  *")

elif r == 4: # prints pater of 4
    stdio.writeln("* *")
    stdio.writeln("   ")
    stdio.writeln("* *")

elif r == 5: # prints pater of 5
    stdio.writeln("* *")
    stdio.writeln(" * ")
    stdio.writeln("* *")

else:   # prints pater of 6
    stdio.writeln("* *")
    stdio.writeln("* *")
    stdio.writeln("* *")