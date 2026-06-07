"""
    Fibonacci Series
    ----------------
    Its an infinite sequence of numbers where each number is the sum of the two preceding ones
    0,1,1,2,3,5,8,...

    f(n) = f(n-1)+f(n-2)

    Implementation
    1. Loop
    2. Recursion

    ref: w3schools
"""

# length of series
n = 10

i0 = 0
i1 = 1

# LOOP
if n==1:
    print(i0)
elif n==2:
    print(i0, i1)
else:
    print('\n Loop v1 : ')
    # VERSION - 1
    #  using a 3rd variable
    #  swapping values
    series = [i0,i1]
    for i in range(2,n):
        ii = i0+i1
        i0 = i1
        i1 = ii
        series.append(ii)
    
    print(series)

    # VERSION - 2
    print('\n Loop v2 : ')
    # using the prev 2 values of the list
    i0 = 0
    i1 = 1
    series = [i0,i1]

    for i in range(2,n):
        # range(2,n)
        # as list indexing starts from 0
        series.append(series[i-1]+series[i-2])

    print(series)


# RECURSION
print('\n Recursion : ')
n_i = 2
i0 = 0
i1 = 1
print(i0)
print(i1)
def recursive(n_i, i0,i1):
    global n
    if n_i < n:
        ii = i0 + i1
        print(ii)
        i0 = i1
        i1 = ii
        n_i += 1
        recursive(n_i, i0, i1)
    else:
        return

recursive(n_i, i0, i1)


# Addaptation of recursion to find the nth number in series
print('\n Finding the nth number in the series : ')
def F(n):
    if n<=1:
        return n
    else:
        return F(n-1)+F(n-2)

print(F(9))


#        F(5)
#         |
#     -----------
#     |          |
#    F(4)       F(3)
#     |          |
#   -----       -----
#   ...
