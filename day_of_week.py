import stdio # imports library for output
import sys # imports library to read command-line arguments

m = int(sys.argv[1]) # read first command-line argument as integer
d = int(sys.argv[2]) # read second command-line argument as integer
y = int(sys.argv[3]) # read third command-line argument as integer

y0 = y - (14 - m ) // 12 #calculations to use for formula
x0 = y0 + y0 // 4 - y0 // 100 + y0 // 400 #calculations to use for formula
m0 = m + 12 * ((14-m) // 12) - 2 #calculations to use for formula
dow = (d + x0 + 31 * m0 // 12) % 7 #calculations with formula to get day of week

names = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Fridy", "Saturday"] #list of week days

stdio.writeln(names[dow]) #prints day in words

