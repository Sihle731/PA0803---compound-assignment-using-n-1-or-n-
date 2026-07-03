##1.2

def main(arr):
    """Emulate the C loop: for i in 0..4 print arr[++n]."""
    n = 0
    arr = [10, 12, 14, 16, 18]
    for i in range(5):
        n += 1  # no ++ in Python; use += 1 to emulate ++n
        print(arr[n], end=' ')
    print()


main()

##1.3

def arr_numbers(arr):
    """Print arr[++n] repeatedly but stop before indexing past the end."""
    n = 0
    i = 0

while i < len(arr):
    print(arr[n], end=' ')
    n= n +  1
    i = i + 1

arr = [10, 12, 14, 16, 18]
arr_numbers(arr)

