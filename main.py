# AERT - Algorithmic Efficiency & Recursion Toolkit
# Roll No: 2501730428
# Name: Priyanshu Nayan

# -----------------------------
# Part A: Stack ADT
# -----------------------------
class StackADT:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


# -----------------------------
# Part B: Factorial
# -----------------------------
def factorial(n):
    if n < 0:
        return "Invalid input"
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# -----------------------------
# Fibonacci (Naive + Memo)
# -----------------------------
naive_calls = 0
memo_calls = 0

def fib_naive(n):
    global naive_calls
    naive_calls += 1
    if n <= 1:
        return n
    return fib_naive(n-1) + fib_naive(n-2)


def fib_memo(n, memo={}):
    global memo_calls
    memo_calls += 1
    if n in memo:
        return memo[n]
    if n <= 1:
        memo[n] = n
        return n
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]


# -----------------------------
# Part C: Tower of Hanoi
# (Using Stack to store moves)
# -----------------------------
hanoi_stack = StackADT()

def hanoi(n, source, auxiliary, destination):
    if n == 1:
        move = f"Move disk 1 from {source} to {destination}"
        hanoi_stack.push(move)
        return
    hanoi(n-1, source, destination, auxiliary)
    move = f"Move disk {n} from {source} to {destination}"
    hanoi_stack.push(move)
    hanoi(n-1, auxiliary, source, destination)


# -----------------------------
# Part D: Recursive Binary Search
# -----------------------------
def binary_search(arr, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)


# -----------------------------
# Main Function (All Tests)
# -----------------------------
def main():
    output = []

    # Factorial Tests
    output.append("Factorial Tests:")
    for n in [0, 1, 5, 10]:
        output.append(f"factorial({n}) = {factorial(n)}")

    # Fibonacci Tests
    output.append("\nFibonacci Tests:")
    for n in [5, 10, 20, 30]:
        global naive_calls, memo_calls
        naive_calls = 0
        memo_calls = 0

        naive_result = fib_naive(n)
        memo_result = fib_memo(n, {})

        output.append(f"\nFib({n})")
        output.append(f"Naive Result: {naive_result}, Calls: {naive_calls}")
        output.append(f"Memo Result: {memo_result}, Calls: {memo_calls}")

    # Tower of Hanoi (N=3)
    output.append("\nTower of Hanoi (N=3):")
    hanoi(3, 'A', 'B', 'C')
    while not hanoi_stack.is_empty():
        output.append(hanoi_stack.pop())

    # Binary Search Tests
    output.append("\nBinary Search Tests:")
    arr = [1, 3, 5, 7, 9, 11, 13]
    for key in [7, 1, 13, 2]:
        index = binary_search(arr, key, 0, len(arr)-1)
        output.append(f"Search {key} -> Index: {index}")

    # Empty array case
    index = binary_search([], 5, 0, -1)
    output.append(f"Search in empty array -> {index}")

    # Save output to file
    with open("output.txt", "w") as f:
        for line in output:
            f.write(line + "\n")

    print("Execution complete. Output saved to output.txt")


if __name__ == "__main__":
    main()