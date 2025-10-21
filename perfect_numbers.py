import stdio  # for output
import sys    # for command-line args

n = int(sys.argv[1])  # read n

for i in range(2, n + 1):  # check each number from 2 to n
    total = 0  # sum of divisors
    for j in range(1, i // 2 + 1):  # divisors go from 1 to i/2
        if i % j == 0:  # if j divides i
            total = total + j  # add j to total
    if total == i:  # if sum equals the number
        stdio.writeln(i)  # print result
