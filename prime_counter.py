import stdio  # for output
import sys    # for command-line input

n = int(sys.argv[1])  # read n
count = 0  # how many primes we find

for i in range(2, n + 1):  # check each number 2 to n
    j = 2  # start dividing from 2
    while j <= i / j:  # while j <= i/j
        if i % j == 0:  # if j divides i
            break  # not prime
        j = j + 1  # next j
    if j > i / j:  # if no divisor found
        count = count + 1  # one more prime

stdio.writeln(count)  # print primes
