# Write a C++ program for Linear Search.
#include <iostream>
using namespace std;

int main()
{
    int arr[5] = {10, 20, 30, 40, 50};
    int key, found = 0;

    cout << "Enter element to search: ";
    cin >> key;

    for(int i = 0; i < 5; i++)
    {
        if(arr[i] == key)
        {
            cout << "Element found at index " << i;
            found = 1;
            break;
        }
    }

    if(found == 0)
    {
        cout << "Element not found";
    }

    return 0;
}


// Implement Binary Search on a Sorted Array
#include <iostream>
using namespace std;

int main()
{
    int arr[5] = {10, 20, 30, 40, 50};
    int key, low = 0, high = 4, mid;
    int found = 0;

    cout << "Enter element to search: ";
    cin >> key;

    while(low <= high)
    {
        mid = (low + high) / 2;

        if(arr[mid] == key)
        {
            cout << "Element found at index " << mid;
            found = 1;
            break;
        }
        else if(arr[mid] < key)
        {
            low = mid + 1;
        }
        else
        {
            high = mid - 1;
        }
    }

    if(found == 0)
    {
        cout << "Element not found";
    }

    return 0;
}


// Sort Array Using Bubble Sort and Count Swaps
#include <iostream>
using namespace std;

int main()
{
    int arr[5] = {5, 3, 8, 2, 1};
    int swaps = 0;

    for(int i = 0; i < 5; i++)
    {
        for(int j = 0; j < 5-i-1; j++)
        {
            if(arr[j] > arr[j+1])
            {
                int temp = arr[j];
                arr[j] = arr[j+1];
                arr[j+1] = temp;

                swaps++;
            }
        }
    }

    cout << "Sorted array: ";

    for(int i = 0; i < 5; i++)
    {
        cout << arr[i] << " ";
    }

    cout << "\nTotal swaps: " << swaps;

    return 0;
}



// Reverse an Array Without Using Extra Array

#include <iostream>
using namespace std;

int main()
{
    int arr[5] = {10, 20, 30, 40, 50};

    int left = 0;
    int right = 4;

    while(left < right)
    {
        int temp = arr[left];
        arr[left] = arr[right];
        arr[right] = temp;

        left++;
        right--;
    }

    cout << "Reversed array: ";

    for(int i = 0; i < 5; i++)
    {
        cout << arr[i] << " ";
    }

    return 0;
}