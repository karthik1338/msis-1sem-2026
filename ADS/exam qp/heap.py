list = [4, 18, 6, 8, 13, 12, 19, 7, 3, 2]

def heapify(arr,n,i):
    l = i
    left = 2*i+1
    right = 2*i+2

    if left< n and arr[left]>arr[l]:
        l = left

    if right <n and arr[right]>arr[l]:
        l = right

    if i != l:
        arr[i],arr[l] = arr[l],arr[i]
        heapify(arr,n,l)


def heapsort(arr):
    n = len(arr)
    for i in range(n//2-1,-1,-1):
        heapify(arr,n,i)

    for i in range(n-1,0,-1):
        arr[0],arr[i] = arr[i],arr[0]
        heapify(arr,i,0)

    return arr



x = heapsort(list)

print(x)


