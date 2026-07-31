n = 5

for i in range(1, n + 1):
    print(i)

print("Loop runs:", n, "times")
print("***************************")

n = 20

for i in range(1, n + 1):
    print(i)

print("Loop runs:", n, "times")
print("***************************")

n = 5
count = 0

for i in range(1, n + 1):
    for j in range(1, n + 1):
        print(i, j)
        count += 1

print("Total prints:", count)
print("***************************")

n = 10
count = 0

for i in range(1, n + 1):
    for j in range(1, n + 1):
        print(i, j)
        count += 1

print("Total prints:", count)
print("***************************")