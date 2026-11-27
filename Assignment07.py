# NUMPY PRACTICAL EXERCISES (1 TO 40)

import numpy as np

# 1. Create NumPy array from a list
arr = np.array([1, 2, 3, 4, 5])
print("1.", arr)

# 2. Access element at index 2
print("2.", np.array([10, 20, 30, 40])[2])

# 3. Array containing integers from 1 to 10
print("3.", np.arange(1, 11))

# 4. Array containing five zeros
print("4.", np.zeros(5))

# 5. 3 x 3 array containing ones
print("5.\n", np.ones((3, 3)))

# 6. Find shape of array
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("6.", arr.shape)

# 7. Find number of dimensions
arr = np.array([[1, 2], [3, 4], [5, 6]])
print("7.", arr.ndim)

# 8. Extract elements from index 1 to 3
arr = np.array([10, 20, 30, 40, 50])
print("8.", arr[1:4])

# 9. Multiply every element by 10
arr = np.array([1, 2, 3, 4, 5])
print("9.", arr * 10)

# 10. Sum, mean, maximum and minimum
arr = np.array([12, 5, 8, 20, 15])
print("10. Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# 11. Extract even numbers
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("11.", arr[arr % 2 == 0])

# 12. Sort array in ascending order
arr = np.array([5, 2, 8, 1, 9, 3])
print("12.", np.sort(arr))

# 13. Find indices of elements greater than 50
arr = np.array([10, 60, 30, 80, 45, 90])
print("13.", np.where(arr > 50))

# 14. Reshape array into 2 x 3
arr = np.array([1, 2, 3, 4, 5, 6])
print("14.\n", arr.reshape(2, 3))

# 15. Element-wise operations
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("15. Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# 16. Matrix multiplication
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print("16.\n", np.dot(a, b))

# 17. Transpose of matrix
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("17.\n", arr.T)

# 18. Replace values greater than 3 with 100
arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3] = 100
print("18.", arr)

# 19. Create 5 x 5 array and extract second row and third column
arr = np.arange(1, 26).reshape(5, 5)
print("19. Array:\n", arr)
print("Second row:", arr[1])
print("Third column:", arr[:, 2])

# 20. Row sums, column sums, mean and elements > 45
arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])

print("20. Row sums:", np.sum(arr, axis=1))
print("Column sums:", np.sum(arr, axis=0))
print("Overall mean:", np.mean(arr))
print("Elements greater than 45:", arr[arr > 45])

# 21. Even numbers from 2 to 20
print("21.", np.arange(2, 21, 2))

# 22. 10 equally spaced values between 0 and 1
print("22.", np.linspace(0, 1, 10))

# 23. Index of maximum value
arr = np.array([3, 7, 2, 9, 4, 8])
print("23.", np.argmax(arr))

# 24. Reverse an array
arr = np.array([10, 20, 30, 40, 50])
print("24.", arr[::-1])

# 25. Find unique values
arr = np.array([1, 2, 2, 3, 4, 4, 5])
print("25.", np.unique(arr))

# 26. Count elements greater than 25
arr = np.array([10, 30, 15, 40, 25, 50])
print("26.", np.sum(arr > 25))

# 27. Convert 1D array into 3 x 3
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print("27.\n", arr.reshape(3, 3))

# 28. Flatten 2D array into 1D
arr = np.array([[1, 2], [3, 4], [5, 6]])
print("28.", arr.flatten())

# 29. Concatenate two arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("29.", np.concatenate((a, b)))

# 30. Split array into three equal parts
arr = np.array([1, 2, 3, 4, 5, 6])
print("30.", np.split(arr, 3))

# 31. Standard deviation
arr = np.array([10, 20, 30, 40, 50])
print("31.", np.std(arr))

# 32. Variance
arr = np.array([2, 4, 6, 8, 10])
print("32.", np.var(arr))

# 33. Cumulative sum
arr = np.array([1, 2, 3, 4, 5])
print("33.", np.cumsum(arr))

# 34. Cumulative product
arr = np.array([1, 2, 3, 4, 5])
print("34.", np.cumprod(arr))

# 35. Replace odd numbers with -1
arr = np.array([1, 2, 3, 4, 5, 6, 7])
arr[arr % 2 != 0] = -1
print("35.", arr)

# 36. Maximum value in each row
arr = np.array([[1, 5, 3],
                [8, 2, 6],
                [4, 9, 7]])
print("36.", np.max(arr, axis=1))

# 37. Minimum value in each column
arr = np.array([[5, 2, 8],
                [1, 7, 3],
                [6, 4, 9]])
print("37.", np.min(arr, axis=0))

# 38. Create 4 x 4 identity matrix
print("38.\n", np.eye(4))

# 39. Generate 3 x 3 random integers between 1 and 20
print("39.\n", np.random.randint(1, 21, size=(3, 3)))

# 40. Find common elements in two arrays
a = np.array([1, 2, 3, 4, 5])
b = np.array([3, 4, 5, 6, 7])
print("40.", np.intersect1d(a, b))


# Sample student data
# Columns: Age, Math Marks, Science Marks

students = np.array([
    [18, 85, 90],
    [19, 92, 88],
    [20, 78, 95],
    [18, 95, 72],
    [21, 65, 80],
    [17, 88, 85]
])

# 1. Get the shape of the matrix
print("\nExercise 1. Shape:", students.shape)

# 2. Find average age of students
print("Exercise 2. Average age:", np.mean(students[:, 0]))

# 3. Extract Math marks of all students
print("Exercise 3. Math marks:", students[:, 1])

# 4. Find highest Science mark
print("Exercise 4. Highest Science mark:", np.max(students[:, 2]))

# 5. Get details of students scoring more than 90 in Math
print("Exercise 5. Students scoring above 90 in Math:")
print(students[students[:, 1] > 90])

# 6. Increase Math marks of all students by 5
students[:, 1] = students[:, 1] + 5
print("Exercise 6. Updated student data:\n", students)

# 7. Count students younger than 19
print("Exercise 7. Students younger than 19:",
      np.sum(students[:, 0] < 19))

# 8. Average marks in each subject (column-wise mean)
print("Exercise 8. Average Math and Science marks:",
      np.mean(students[:, 1:3], axis=0))

# 9. Students scoring at least 80 in both subjects
print("Exercise 9. Students scoring at least 80 in both:")
print(students[(students[:, 1] >= 80) &
               (students[:, 2] >= 80)])

# 10. Replace Science marks below 75 with 0
students[students[:, 2] < 75, 2] = 0
print("Exercise 10. Updated Science marks:\n", students)
