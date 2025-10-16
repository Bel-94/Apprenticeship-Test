numbers = [1, 2, 3, 4, 5]
for i in range(len(numbers)):
    if i % 2 == 0:
        numbers.remove(i)
print(numbers)


# 1. What’s wrong with the code?
# The code attempts to remove elements from the list while
# iterating over it using indices.
# This can lead to skipping elements or causing index errors
# because the list size changes during iteration.

# 2. What will it output?
# It will raise a ValueError when it tries to remove
# an element that is not in the list.

# 3. How would you fix it to remove even numbers correctly?
numbers = [1, 2, 3, 4, 5]
numbers = [num for num in numbers if num % 2 != 0]
print(numbers)  # Output should be [1, 3, 5]





