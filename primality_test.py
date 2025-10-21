import stdio  # for output
import sys    # for command-line args

n = int(sys.argv[1])  # read n

i = 2  # start from 2

while i <= n / i:  # loop while i ≤ n/i
    if n % i == 0:  # if i divides n
        break  # stop, not prime
    i = i + 1  # next number

if i > n / i:  # no divisor found
    stdio.writeln(True)  # prime
else:  # divisor found
    stdio.writeln(False)  # not prime
