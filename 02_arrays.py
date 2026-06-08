"""
    ARRAY / LIST
    ------------
    its a data structure, that contains/store multiple values/elements
    index starts with 0

    if length of structure i n
    then the index range will be 0 -> n-1 (inclusive)

    range(n) -> 0 - n-1

    1. Min val from a list
"""

n_range = 10
print(f"range({n_range}) : {[i for i in range(n_range)]}")

import random

n = random.randint(10, 100)
print(f"length of list : {n}")
random_list = [random.randint(10, 100) for _ in range(n)]
print(random_list)

# 1. Min val from a list
def minval(n, random_list):
    print('1. Min val from a list')

    i_min = random_list[0]

    for i in random_list:
        if i <= i_min:
            i_min = i

    print(f"Min value (algo) : {i_min}")

    print(f"Min value (min - function) : {min(random_list)}")

# 2. Bubble Sort
def bubble_sort(n, random_list):
    print('\n2. Bubble Sort')
    # Time Complexity : O(n^2)
    # 2 adjacent values are checked at a time
    # i.e.  f(i-1), f(i); f(i), f(i+1); ...
    # In each loop the largest values get pushed to the end
    # i.e. ..., max(n-1), max(n)
    # by swapping/interchanging with lower values
    # Note: in each loop the number of elements to be checked
    # in the Inner Loop reduces by 1.
    raw_list = random_list
    for i in range(n-1):
        is_swapped = False
        for j in range(n-i-1):
            if raw_list[j]>raw_list[j+1]:
                temp = random_list[j]
                raw_list[j] = raw_list[j+1]
                raw_list[j+1] = temp

                is_swapped=True
        if not is_swapped:
            break

    # is_swapped = False -> True -> False
    # is used so that in case the list gets sorted early
    # i.e. i < n-1
    # then it will end there (early on)
    # rather then going through all the loops
    print(raw_list)

# 3. Selection Sort
def selection_sort(n, random_list):
    print('\n3. Selection Sort')
    # Time Complexity : O(n^2)
    # in each iteration min value taken
    # (from the remining elements)
    # and moved to the front
    # (behind the prev element)
    raw_list = random_list
    for i in range(n-1):
        min_i = i

        for j in range(i+1,n):
            if raw_list[j]<raw_list[min_i]:
                min_i = j
        
        # REMOVE, INSERT, ATTACH
        # takes more time comparitive
        # to swapping values
        # min_val = raw_list.pop(min_i)
        # raw_list.insert(i, min_val)

        # SWAP Values
        temp = raw_list[i]
        raw_list[i] = raw_list[min_i]
        raw_list[min_i] = temp
    print(raw_list)

# 3. Insertion Sort
def insertion_sort(n, random_list):
    print('\n3. Insertion Sort')
    # Time Complexity : O(n^2)
    # in each iteration the arr[i] is moved to -> j
    # such that, arr[j-1]<arr[j]<arr[j+1]
    # the elements < i, or on the left hand side of i are sorted
    # the elements > i, or on the right hand side of i are unsorted
    # therefore, take i,
    # Check position in LEFT SIDE of the array/list
    raw_list = random_list

    # range(1,n) as for 0th value there's no possible movement
    for i in range(1,n):
        min_i = i
        curr_val = raw_list[i]

        # range(start, stop(exclusive), step(jump))
        # if step is negative, then it starts from reverse
        for j in range(i-1, -1, -1):
            if raw_list[j]>curr_val:
                raw_list[j+1]=raw_list[j]
                min_i = j
            else:
                break
        
        raw_list[min_i] = curr_val

    print(raw_list)

if __name__=='__main__':
    minval(n, random_list)
    bubble_sort(n, random_list)
    selection_sort(n, random_list)
    insertion_sort(n, random_list)