import stdio # imports library for output
import sys # imports library to read command-line arguments



n = int(sys.argv[1]) # Read n from command line


dragon = "F" #Starts with F


for i in range(1, n + 1): # Build seq step by step
   
    reversed_seq = dragon[::-1]  # Reverse the previous sequence
   
    swapped = "" #space for new seq
    for c in reversed_seq:  # Swap L <-> R in the reversed sequence
        if c == "L":
            swapped += "R"
        elif c == "R":
            swapped += "L"
        else:
            swapped += c

   
    dragon = dragon + "L" + swapped  # Combine seq


stdio.writeln(dragon) # print final seq