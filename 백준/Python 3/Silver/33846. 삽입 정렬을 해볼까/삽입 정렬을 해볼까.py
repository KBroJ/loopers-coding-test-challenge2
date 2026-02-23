import sys

def insertion_sort(n, t):

    arr = list(map(int, sys.stdin.readline().split()))   
    return sorted(arr[:t])+arr[t:]

n, t = map(int, sys.stdin.readline().split())
print(*insertion_sort(n, t))