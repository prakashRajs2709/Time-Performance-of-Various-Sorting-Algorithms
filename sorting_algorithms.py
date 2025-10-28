from time import time
from typing import List
import heapq
def bubble_sort(nums: List[int]):
    print("Bubble Sort")
    n = len(nums)
    cnt=0
    t1 = time()
    for i in range(n):
        for j in range(i):
            if nums[j]>nums[i]:
                cnt+=1
                nums[i],nums[j] = nums[j],nums[i]
    t2 = time()
    time_taken = (t2-t1)*1000
    print(f"Sorted Array :{nums}")
    print(f"Time taken for the logic to execute : {time_taken}")


def default_sort(nums: List[int]):
    print("Default Sort (Tim Sort)")
    t1 = time()
    nums.sort()
    t2 = time()
    time_taken = (t2-t1)*1000
    print(f"Sorted Array :{nums}")
    print(f"Time taken for the logic to execute : {time_taken}")

def default_sort_two(nums: List[int]):
    print("Default Sort using Sorted() (Tim Sort)")
    t1 = time()
    nums = sorted(nums)
    t2 = time()
    time_taken = (t2-t1)*1000
    print(f"Sorted Array :{nums}")
    print(f"Time taken for the logic to execute : {time_taken}")

def heap_sort(nums: List[int]):
    print("Default Sort using Heap Sort()")
    n = len(nums)
    sorted_nums = []
    t1 = time()
    heapq.heapify(nums)
    for _ in range(n):
        sorted_nums.append(heapq.heappop(nums))
    t2 = time()
    time_taken = (t2-t1)*1000
    print(f"Sorted Array :{sorted_nums}")
    print(f"Time taken for the logic to execute : {time_taken}")

def insertion_sort(nums: List[int]):
    print("Default Sort using Insertion Sort")
    n = len(nums)
    sorted_nums = []
    t1 = time()
    key = 0
    for i in range(1,n):
        key = nums[i]
        j = i-1
        while j>=0 and key<nums[j]:
            nums[j+1]=nums[j]
            j-=1
        nums[j+1] = key
    t2 = time()
    time_taken = (t2-t1)*1000
    print(f"Sorted Array :{nums}")
    print(f"Time taken for the logic to execute : {time_taken}")