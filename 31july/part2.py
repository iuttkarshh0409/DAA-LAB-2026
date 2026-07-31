# Part 2: Stack Implementation

stack = []

# Push tasks into the stack
stack.append("Task1")
stack.append("Task2")
stack.append("Task3")
stack.append("Task4")
stack.append("Task5")

print("Tasks completed using Stack (LIFO):")

while len(stack) > 0:
    print(stack.pop())

print("\nPrinter should use: Queue (FIFO)")
print("Printing Order:")
print("Task1")
print("Task2")
print("Task3")
print("Task4")
print("Task5")