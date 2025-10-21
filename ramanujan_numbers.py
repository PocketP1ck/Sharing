import stdio  # for output
import sys    # for command-line args

n = int(sys.argv[1])  # read n

a = 1  # start a at 1
while a**3 <= n:  # while a^3 ≤ n
    b = a + 1  # b starts just after a
    while a**3 + b**3 <= n:  # while a^3 + b^3 ≤ n
        c = a + 1  # c starts just after a (ensures c ≠ a)
        while c**3 <= n:  # while c^3 ≤ n
            d = c + 1  # d starts just after c
            while c**3 + d**3 <= n:  # while c^3 + d^3 ≤ n
                x = a**3 + b**3  # sum for (a, b)
                y = c**3 + d**3  # sum for (c, d)
                if x == y and b != c and b != d:  # equal sums, all four distinct
                    stdio.writeln(  # print in the required format
                        str(x) + " = " +
                        str(a) + "^3 + " + str(b) + "^3 = " +
                        str(c) + "^3 + " + str(d) + "^3"
                    )
                d = d + 1  # next d
            c = c + 1  # next c
        b = b + 1  # next b
    a = a + 1  # next a

