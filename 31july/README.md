# Part 1: Trace It Yourself

## Aim

To find the largest element in a list by comparing one element at a time and sort the given list in ascending order.

---

## Problem Statement

Given the list:

```text
8, 3, 15, 6, 2
```

Perform the following tasks:

1. Find the largest element by checking one number at a time.
2. Count the number of comparisons made.
3. Sort the list from smallest to largest.
4. Write the dry run of the algorithm.

---

## Input

```python
numbers = [8, 3, 15, 6, 2]
```

---

## Expected Output

```text
Largest element: 15
Comparisons made: 4
Sorted list: [2, 3, 6, 8, 15]
```

---

## Algorithm

### Finding the Largest Element

1. Assume the first element is the largest.
2. Compare each remaining element with the current largest.
3. If a larger element is found, update the largest value.
4. Continue until all elements have been compared.
5. Display the largest element and the total number of comparisons.

### Sorting the List

1. Create a copy of the original list.
2. Find the smallest element in the temporary list.
3. Append it to a new sorted list.
4. Remove the smallest element from the temporary list.
5. Repeat until the temporary list becomes empty.
6. Display the sorted list.

---

## Dry Run

### Finding the Largest Element

Initial List

```text
[8, 3, 15, 6, 2]
```

| Step | Current Element | Largest So Far | Comparisons |
|------|-----------------|----------------|------------|
| Initial | 8 | 8 | 0 |
| 1 | 3 | 8 | 1 |
| 2 | 15 | 15 | 2 |
| 3 | 6 | 15 | 3 |
| 4 | 2 | 15 | 4 |

Final Largest Element

```text
15
```

---

### Sorting Dry Run

Initial List

```text
[8, 3, 15, 6, 2]
```

#### Iteration 1

Smallest Element = **2**

```text
Sorted List : [2]
Remaining List : [8, 3, 15, 6]
```

---

#### Iteration 2

Smallest Element = **3**

```text
Sorted List : [2, 3]
Remaining List : [8, 15, 6]
```

---

#### Iteration 3

Smallest Element = **6**

```text
Sorted List : [2, 3, 6]
Remaining List : [8, 15]
```

---

#### Iteration 4

Smallest Element = **8**

```text
Sorted List : [2, 3, 6, 8]
Remaining List : [15]
```

---

#### Iteration 5

Smallest Element = **15**

```text
Sorted List : [2, 3, 6, 8, 15]
Remaining List : []
```

---

## Time Complexity

### Finding the Largest Element

| Case | Complexity |
|------|------------|
| Best | O(n) |
| Average | O(n) |
| Worst | O(n) |

**Reason:**  
Every element must be compared once to ensure the maximum element is found.

---

### Sorting

| Case | Complexity |
|------|------------|
| Best | O(n²) |
| Average | O(n²) |
| Worst | O(n²) |

**Reason:**  
The algorithm repeatedly scans the remaining unsorted list to find the smallest element, resulting in nested iterations.

---

## Space Complexity

| Operation | Complexity |
|-----------|------------|
| Finding Largest | O(1) |
| Sorting | O(n) |

The sorting algorithm requires an additional list (`sorted_list`) to store the sorted elements.

---


## Sample Output

```text
Largest element: 15
Comparisons made: 4
Sorted list: [2, 3, 6, 8, 15]
```
# Part 2: Stack or Queue

## Aim

To understand the difference between **Stack (LIFO)** and **Queue (FIFO)** by processing tasks in different orders and identifying the appropriate data structure for a printer.

---

## Problem Statement

Five tasks arrive in the following order:

```text
Task1
Task2
Task3
Task4
Task5
```

Perform the following:

1. Process the tasks using a **Stack**.
2. Write the order in which the tasks are completed.
3. Identify which data structure a printer should use.
4. Write the printing order for the printer.

---

## Input

```text
Task1
Task2
Task3
Task4
Task5
```

---

## Output

### Stack (LIFO)

```text
Task5
Task4
Task3
Task2
Task1
```

### Printer (Queue - FIFO)

```text
Task1
Task2
Task3
Task4
Task5
```

---

## Algorithm

### Stack

1. Create an empty stack.
2. Push Task1 to Task5 into the stack.
3. Pop each task until the stack becomes empty.
4. Display the order of completion.

### Printer

1. Printer follows the **First In First Out (FIFO)** principle.
2. Therefore, jobs are printed in the same order they arrive.

---

## Dry Run

### Push Operations

| Step | Operation | Stack |
|------|-----------|-----------------------------|
| 1 | Push Task1 | Task1 |
| 2 | Push Task2 | Task1, Task2 |
| 3 | Push Task3 | Task1, Task2, Task3 |
| 4 | Push Task4 | Task1, Task2, Task3, Task4 |
| 5 | Push Task5 | Task1, Task2, Task3, Task4, Task5 |

---

### Pop Operations

| Step | Removed | Remaining Stack |
|------|---------|-----------------|
| 1 | Task5 | Task1, Task2, Task3, Task4 |
| 2 | Task4 | Task1, Task2, Task3 |
| 3 | Task3 | Task1, Task2 |
| 4 | Task2 | Task1 |
| 5 | Task1 | Empty |

---

### Final Stack Order

```text
Task5
Task4
Task3
Task2
Task1
```

---

## Printer Order

Since a printer processes jobs in the order they arrive, it uses a **Queue (FIFO)**.

```text
Task1
Task2
Task3
Task4
Task5
```

---

## Data Structure Used

### Stack

A Stack follows the **Last In First Out (LIFO)** principle. The last task inserted is the first one to be removed.

---

## Time Complexity

| Operation | Complexity |
|-----------|------------|
| Push | O(1) |
| Pop | O(1) |

Processing all five tasks takes **O(n)** time.

---

## Space Complexity

| Operation | Complexity |
|-----------|------------|
| Stack Storage | O(n) |

The stack stores all tasks before they are removed.

---

# Part 4: Count the Steps

## Aim

To understand how the number of loop iterations changes with different loop structures and analyze their time complexity.

---

## Problem Statement

### Question 1

```text
FOR i = 1 TO 5
    PRINT i
```

- How many times does the loop run?
- If the loop runs from **1 to n** and **n = 20**, how many times will it run?

### Question 2

```text
FOR i = 1 TO 5
    FOR j = 1 TO 5
        PRINT i, j
```

- How many times does the inner `PRINT` statement execute?
- If both loops run from **1 to n** and **n = 10**, how many times will `PRINT` execute?

---

# Solution

## Python Code (Single Loop)

```python
n = 5

for i in range(1, n + 1):
    print(i)

print("Loop runs:", n, "times")
```

### Output

```text
1
2
3
4
5

Loop runs: 5 times
```

---

## Python Code (Nested Loop)

```python
n = 5
count = 0

for i in range(1, n + 1):
    for j in range(1, n + 1):
        print(i, j)
        count += 1

print("Total prints:", count)
```

### Output

```text
1 1
1 2
1 3
1 4
1 5
...
5 5

Total prints: 25
```

---

# Input

### Single Loop

```text
n = 5
```

### Nested Loop

```text
n = 5
```

---

# Output

### Single Loop

```text
Loop runs: 5 times
```

If `n = 20`

```text
Loop runs: 20 times
```

---

### Nested Loop

```text
Total prints: 25
```

If `n = 10`

```text
Total prints: 100
```

---

# Dry Run

## Single Loop

| Iteration | Value of i | Printed |
|-----------|------------|----------|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 3 | 3 |
| 4 | 4 | 4 |
| 5 | 5 | 5 |

**Total Iterations = 5**

---

## Nested Loop

| i | j Values | Number of Prints |
|---|----------|-----------------|
| 1 | 1,2,3,4,5 | 5 |
| 2 | 1,2,3,4,5 | 5 |
| 3 | 1,2,3,4,5 | 5 |
| 4 | 1,2,3,4,5 | 5 |
| 5 | 1,2,3,4,5 | 5 |

Total Prints

```text
5 × 5 = 25
```

---

# Time Complexity

## Single Loop

| Case | Complexity |
|------|------------|
| Best | O(n) |
| Average | O(n) |
| Worst | O(n) |

**Reason:**  
The loop executes exactly one time for each value from `1` to `n`.

---

## Nested Loop

| Case | Complexity |
|------|------------|
| Best | O(n²) |
| Average | O(n²) |
| Worst | O(n²) |

**Reason:**  
For every iteration of the outer loop, the inner loop runs `n` times. Therefore, the total number of executions is `n × n`.

---

# Space Complexity

| Program | Complexity |
|---------|------------|
| Single Loop | O(1) |
| Nested Loop | O(1) |

Only a few variables (`i`, `j`, and `count`) are used, regardless of the input size.

---
