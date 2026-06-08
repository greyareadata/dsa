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

# 4. Insertion Sort
def insertion_sort(n, random_list):
    print('\n4. Insertion Sort')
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

# 5. Quick Sort
def quick_sort(m, random_list):
    print('\n5. Quick Sort')
    # Time Complexity : O(n.logn) - O(n^2)
    # Note: Use of RECURSION
    # take a pivot element
    # numbers lower to the pivot on its left
    # numbers higher to the pivot on its right
    # this is one recursion
    # this happens for all elements on the left and right of pivot

    raw_list = random_list

    print('5.1 Simple Quick Sort')
    def quicksort(raw_list):
        if len(raw_list)<=1:
            return raw_list
        
        pivot = raw_list[len(raw_list)//2] # mid point
        left = [i for i in raw_list if i<pivot]
        mid = [i for i in raw_list if i==pivot]
        right = [i for i in raw_list if i>pivot]

        return quicksort(left) + mid + quicksort(right)
    
    raw_list = quicksort(raw_list)
    print(raw_list)
    
    # ------------------

    print('5.2 Inplace Quick Sort')
    # Note: Here consideration of pivot is different
    # to the pivot in Simple Quick Sort.

    # Always starts with the last element i.e pivot
    # in an ith iteration, if x < pivot
    # then arr[i]=x
    # again if i+1 iteration if x < pivot
    # then arr[i+1]=x
    # at end of iteration arr[i+m+1] = pivot
    # where, m is the number of elements
    # that are less then pivot
    # this is one recursion
    # this happens for all elements on the left and right of partition
    raw_list = random_list
    def partition(raw_list, low, high):
        pivot = raw_list[high]
        i = low - 1

        for j in range(low, high):
            if raw_list[j] <= pivot:
                i = i + 1

                temp = raw_list[i]
                raw_list[i] = raw_list[j]
                raw_list[j] = temp
        
        temp = raw_list[i+1]
        raw_list[i+1] = raw_list[high]
        raw_list[high] = temp
        return i + 1
        
    def inplace_quicksort(raw_list, low=0, high=None):
        if high is None:
            high = len(raw_list) - 1 # Index of the last element
        
        if low<high:
            pivot_idx = partition(raw_list, low, high)
            inplace_quicksort(raw_list, low, pivot_idx-1)
            inplace_quicksort(raw_list, pivot_idx+1, high)
    
    inplace_quicksort(raw_list)
    print(raw_list)

# 6. Counting Sort
def counting_sort(m, random_list):
    print('\n6. Counting Sort')
    # Time Complexity : O(n) - O(n+k) - O(n^2)

    print('6.1 Simple Counting Sort')
    # Given all values > 0
    # An 0 list is created with the length of 
    # max calue of the unsorted list
    # for each index wrt the value of the list
    # frequency is maintained
    # and there is order as per frequency
    # is re-generated

    raw_list = random_list
    max_val = max(raw_list)
    count = [0]*(max_val+1)

    for i in raw_list:
        count[i] += 1
    
    raw_list=list()

    for i,r in enumerate(count):
        raw_list.extend([i]*r)
    
    print(raw_list)

    print('6.2 Counting sort including -ver numbers')

    def counting_sort_inc_negative(raw_list):
        if not raw_list:
            return raw_list

        max_val = max(raw_list)
        min_val = min(raw_list)
        range_val = max_val - min_val + 1

        count = [0] * range_val
        output = [0] * len(raw_list)

        # Count occurrences
        for num in raw_list:
            count[num - min_val] += 1

        # Cumulative count
        for i in range(1, len(count)):
            count[i] += count[i - 1]

        # Build output array (traverse in reverse for stability)
        for num in reversed(raw_list):
            output[count[num - min_val] - 1] = num
            count[num - min_val] -= 1

        return output
    
    raw_list = counting_sort_inc_negative(raw_list)
    print(raw_list)

if __name__=='__main__':
    minval(n, random_list)
    bubble_sort(n, random_list)
    selection_sort(n, random_list)
    insertion_sort(n, random_list)
    quick_sort(n, random_list)
    counting_sort(n, random_list)