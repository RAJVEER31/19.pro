def rec_complexity(n):
    if n <= 1:
        return 1
    else:
        return rec_complexity(n - 1) + rec_complexity(n - 1)

def rec_linear(n):
    if n <= 1:
        return 1
    else:
        return rec_linear(n - 1) + 1   
print("enter a number:")
num = int(input())
result = rec_complexity(num)
print(f"Result for rec_complexity({num}): {result}")
print("This function has exponential time complexity O(2^n).")
print("enter a number:")
num = int(input())
result = rec_linear(num)
print(f"Result for rec_linear({num}): {result}")
print("This function has linear time complexity O(n).")