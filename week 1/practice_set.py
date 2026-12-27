# Implement Linear Search and Binary Search
# linear search
arr = [10, 20, 30, 40, 50]

key = int(input("Enter element to search: "))

found = False

for i in range(len(arr)):
    if arr[i] == key:
        print("Element found at index", i)
        found = True
        break

if not found:
    print("Element not found")



# binary search implementation
arr = [10, 20, 30, 40, 50]

key = int(input("Enter element to search: "))

low = 0
high = len(arr) - 1
found = False

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == key:
        print("Element found at index", mid)
        found = True
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1

if not found:
    print("Element not found")



# Write a program to sort an array using Bubble Sort.
arr = [5, 3, 8, 2, 1]

n = len(arr)

for i in range(n):
    for j in range(0, n-i-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]

print("Sorted array:", arr)


# Find the Largest and Smallest Number in an Array
arr = [10, 25, 5, 40, 15]

largest = arr[0]
smallest = arr[0]

for i in range(len(arr)):
    if arr[i] > largest:
        largest = arr[i]

    if arr[i] < smallest:
        smallest = arr[i]

print("Largest number:", largest)
print("Smallest number:", smallest)


# Reverse an Array In-Place
arr = [10, 20, 30, 40, 50]

left = 0
right = len(arr) - 1

while left < right:
    arr[left], arr[right] = arr[right], arr[left]

    left += 1
    right -= 1

print("Reversed array:", arr)


# Calculate the Average of Numbers Using Arrays
arr = [10, 20, 30, 40, 50]

total = 0

for i in range(len(arr)):
    total = total + arr[i]

average = total / len(arr)

print("Sum:", total)
print("Average:", average)