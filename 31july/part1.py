numbers = [8, 3, 15, 6, 2]

# Finding the largest element
largest = numbers[0]
comparisons = 0

for i in range(1, len(numbers)):
    comparisons += 1
    if numbers[i] > largest:
        largest = numbers[i]

print("Largest element:", largest)
print("Comparisons made:", comparisons)

# Sorting the list (Selection Sort approach)
temp = numbers.copy()
sorted_list = []

while len(temp) > 0:
    smallest = temp[0]

    for num in temp:
        if num < smallest:
            smallest = num

    sorted_list.append(smallest)
    temp.remove(smallest)

print("Sorted list:", sorted_list)