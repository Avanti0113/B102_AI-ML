
# ============================================================
# 1. REVERSE A NUMBER WITHOUT STRING CONVERSION
# ============================================================

def q1():
    n = int(input("Enter number: "))
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n //= 10
    print("Reverse:", rev)


# ============================================================
# 2. CHECK NUMBER PALINDROME
# ============================================================

def q2():
    n = int(input("Enter number: "))
    original = n
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n //= 10
    if original >= 0 and original == rev:
        print("Palindrome")
    else:
        print("Not Palindrome")


# ============================================================
# 3. ARMSTRONG NUMBER
# ============================================================

def q3():
    n = int(input("Enter number: "))
    original = n
    power = len(str(n))
    total = 0
    while n > 0:
        digit = n % 10
        total += digit ** power
        n //= 10
    if original >= 0 and total == original:
        print("Armstrong Number")
    else:
        print("Not Armstrong Number")


# ============================================================
# 4. FACTORIAL USING LOOP
# ============================================================

def q4():
    n = int(input("Enter number: "))
    fact = 1
    if n < 0:
        print("Factorial not possible")
        return
    for i in range(1, n + 1):
        fact *= i
    print("Factorial:", fact)


# ============================================================
# 5. FIBONACCI SERIES
# ============================================================

def q5():
    n = int(input("Enter number of terms: "))
    a, b = 0, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()


# ============================================================
# 6. CHECK PRIME NUMBER
# ============================================================

def q6():
    n = int(input("Enter number: "))
    prime = True
    if n < 2:
        prime = False
    else:
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                prime = False
                break
    if prime:
        print("Prime Number")
    else:
        print("Not Prime")


# ============================================================
# 7. PRIME NUMBERS BETWEEN 1 AND 100
# ============================================================

def q7():
    for n in range(2, 101):
        prime = True
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                prime = False
                break
        if prime:
            print(n, end=" ")
    print()


# ============================================================
# 8. GCD AND LCM
# ============================================================

def q8():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    x, y = abs(a), abs(b)
    while y:
        x, y = y, x % y
    gcd = x
    lcm = abs(a * b) // gcd if gcd != 0 else 0
    print("GCD:", gcd)
    print("LCM:", lcm)


# ============================================================
# 9. REVERSE STRING WITHOUT SLICING
# ============================================================

def q9():
    s = input("Enter string: ")
    rev = ""
    for ch in s:
        rev = ch + rev
    print("Reverse:", rev)


# ============================================================
# 10. STRING PALINDROME
# ============================================================

def q10():
    s = input("Enter string: ")
    rev = ""
    for ch in s:
        rev = ch + rev
    if s == rev:
        print("Palindrome")
    else:
        print("Not Palindrome")


# ============================================================
# 11. COUNT VOWELS, CONSONANTS, DIGITS AND SPECIAL CHARACTERS
# ============================================================

def q11():
    s = input("Enter string: ")
    vowels = consonants = digits = special = 0

    for ch in s:
        if ch.lower() in "aeiou":
            vowels += 1
        elif ch.isalpha():
            consonants += 1
        elif ch.isdigit():
            digits += 1
        elif not ch.isspace():
            special += 1

    print("Vowels:", vowels)
    print("Consonants:", consonants)
    print("Digits:", digits)
    print("Special Characters:", special)


# ============================================================
# 12. FREQUENCY OF EACH CHARACTER
# ============================================================

def q12():
    s = input("Enter string: ")
    freq = {}

    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1

    print("Frequency:", freq)


# ============================================================
# 13. FIRST NON-REPEATING CHARACTER
# ============================================================

def q13():
    s = input("Enter string: ")

    for ch in s:
        if s.count(ch) == 1:
            print("First non-repeating character:", ch)
            return

    print("No non-repeating character")


# ============================================================
# 14. REMOVE DUPLICATE CHARACTERS
# ============================================================

def q14():
    s = input("Enter string: ")
    result = ""

    for ch in s:
        if ch not in result:
            result += ch

    print("Result:", result)


# ============================================================
# 15. CHECK ANAGRAM STRINGS
# ============================================================

def q15():
    s1 = input("Enter first string: ").replace(" ", "").lower()
    s2 = input("Enter second string: ").replace(" ", "").lower()

    if sorted(s1) == sorted(s2):
        print("Anagram")
    else:
        print("Not Anagram")


# ============================================================
# 16. LONGEST WORD IN A SENTENCE
# ============================================================

def q16():
    sentence = input("Enter sentence: ")
    words = sentence.split()

    if words:
        longest = max(words, key=len)
        print("Longest word:", longest)
    else:
        print("No words found")


# ============================================================
# 17. SECOND LARGEST ELEMENT WITHOUT SORT()
# ============================================================

def q17():
    numbers = list(map(int, input("Enter numbers: ").split()))
    largest = second = None

    for n in numbers:
        if largest is None or n > largest:
            second = largest
            largest = n
        elif n != largest and (second is None or n > second):
            second = n

    if second is None:
        print("Second largest does not exist")
    else:
        print("Second largest:", second)


# ============================================================
# 18. REMOVE DUPLICATES FROM LIST WITHOUT SET()
# ============================================================

def q18():
    numbers = list(map(int, input("Enter numbers: ").split()))
    result = []

    for n in numbers:
        if n not in result:
            result.append(n)

    print("List:", result)


# ============================================================
# 19. COMMON ELEMENTS BETWEEN TWO LISTS
# ============================================================

def q19():
    a = list(map(int, input("Enter first list: ").split()))
    b = list(map(int, input("Enter second list: ").split()))
    common = []

    for n in a:
        if n in b and n not in common:
            common.append(n)

    print("Common elements:", common)


# ============================================================
# 20. MOVE ZEROS TO END
# ============================================================

def q20():
    numbers = list(map(int, input("Enter list: ").split()))
    result = [n for n in numbers if n != 0]
    result += [0] * numbers.count(0)

    print("Updated list:", result)


# ============================================================
# 21. FIND MISSING NUMBER FROM 1 TO N
# ============================================================

def q21():
    n = int(input("Enter N: "))
    numbers = list(map(int, input("Enter numbers: ").split()))

    missing = n * (n + 1) // 2 - sum(numbers)

    print("Missing number:", missing)


# ============================================================
# 22. MAXIMUM DIFFERENCE (LARGER ELEMENT APPEARS LATER)
# ============================================================

def q22():
    numbers = list(map(int, input("Enter list: ").split()))

    if len(numbers) < 2:
        print("Not enough elements")
        return

    minimum = numbers[0]
    max_diff = None

    for n in numbers[1:]:
        diff = n - minimum

        if max_diff is None or diff > max_diff:
            max_diff = diff

        minimum = min(minimum, n)

    print("Maximum difference:", max_diff)


# ============================================================
# 23. ROTATE LIST RIGHT BY K POSITIONS
# ============================================================

def q23():
    numbers = list(map(int, input("Enter list: ").split()))
    k = int(input("Enter K: "))

    if numbers:
        k = k % len(numbers)
        if k == 0:
            result = numbers[:]
        else:
            result = numbers[-k:] + numbers[:-k]
    else:
        result = []

    print("Rotated list:", result)


# ============================================================
# 24. FIND PAIRS WITH GIVEN SUM
# ============================================================

def q24():
    numbers = list(map(int, input("Enter list: ").split()))
    target = int(input("Enter target: "))
    pairs = []

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                pairs.append((numbers[i], numbers[j]))

    print("Pairs:", pairs)


# ============================================================
# 25. FREQUENCY OF EACH WORD IN PARAGRAPH
# ============================================================

def q25():
    paragraph = input("Enter paragraph: ").lower()
    words = paragraph.split()
    freq = {}

    for word in words:
        word = word.strip(".,!?;:'\"()")
        if word:
            freq[word] = freq.get(word, 0) + 1

    print("Word frequency:", freq)


# ============================================================
# 26. MERGE TWO DICTIONARIES AND ADD COMMON VALUES
# ============================================================

def q26():
    d1 = {"a": 10, "b": 20}
    d2 = {"b": 30, "c": 40}

    result = d1.copy()

    for key, value in d2.items():
        result[key] = result.get(key, 0) + value

    print("Merged dictionary:", result)


# ============================================================
# 27. SORT DICTIONARY BASED ON VALUES
# ============================================================

def q27():
    d = {"Apple": 50, "Banana": 20, "Mango": 40}

    result = dict(sorted(d.items(), key=lambda item: item[1]))

    print("Sorted dictionary:", result)


# ============================================================
# 28. STUDENT WITH HIGHEST MARKS
# ============================================================

def q28():
    students = [
        {"name": "Amit", "marks": 85},
        {"name": "Rahul", "marks": 92},
        {"name": "Priya", "marks": 90}
    ]

    highest = max(students, key=lambda s: s["marks"])

    print("Student with highest marks:", highest)


# ============================================================
# 29. GROUP WORDS BASED ON FIRST CHARACTER
# ============================================================

def q29():
    words = ["apple", "ant", "ball", "bat", "cat", "car"]
    result = {}

    for word in words:
        first = word[0]
        result.setdefault(first, []).append(word)

    print("Grouped words:", result)


# ============================================================
# 30. CONVERT TWO LISTS INTO DICTIONARY
# ============================================================

def q30():
    keys = ["name", "age", "city"]
    values = ["Amit", 21, "Pune"]

    result = dict(zip(keys, values))

    print("Dictionary:", result)


# ============================================================
# 31. RECURSIVE FACTORIAL
# ============================================================

def factorial(n):
    if n < 0:
        raise ValueError("Negative number not allowed")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def q31():
    n = int(input("Enter number: "))
    print("Factorial:", factorial(n))


# ============================================================
# 32. RECURSIVE SUM OF DIGITS
# ============================================================

def digit_sum(n):
    n = abs(n)

    if n == 0:
        return 0

    return n % 10 + digit_sum(n // 10)


def q32():
    n = int(input("Enter number: "))
    print("Sum of digits:", digit_sum(n))


# ============================================================
# 33. IMPLEMENT OWN MAP() FUNCTION
# ============================================================

def my_map(function, iterable):
    result = []

    for item in iterable:
        result.append(function(item))

    return result


def q33():
    numbers = [1, 2, 3, 4, 5]
    result = my_map(lambda x: x * 2, numbers)

    print("Result:", result)


# ============================================================
# 34. RETURN ONLY EVEN NUMBERS
# ============================================================

def even_numbers(numbers):
    result = []

    for n in numbers:
        if n % 2 == 0:
            result.append(n)

    return result


def q34():
    numbers = [1, 2, 3, 4, 5, 6]
    print("Even numbers:", even_numbers(numbers))


# ============================================================
# 35. FLATTEN A NESTED LIST
# ============================================================

def flatten(lst):
    result = []

    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result


def q35():
    nested = [1, [2, 3], [4, [5, 6]]]
    print("Flattened list:", flatten(nested))


# ============================================================
# 36. STUDENT MANAGEMENT SYSTEM
# ============================================================

def q36():
    students = {}

    while True:
        print("\n1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("Enter student ID: ")

            if sid in students:
                print("Student ID already exists")
                continue

            name = input("Enter name: ")
            age = input("Enter age: ")
            marks = float(input("Enter marks: "))

            students[sid] = {
                "name": name,
                "age": age,
                "marks": marks
            }

            print("Student added successfully")

        elif choice == "2":
            for sid, details in students.items():
                print(sid, details)

        elif choice == "3":
            sid = input("Enter student ID: ")

            if sid in students:
                print(students[sid])
            else:
                print("Student not found")

        elif choice == "4":
            sid = input("Enter student ID: ")

            if sid in students:
                students[sid]["name"] = input("Enter new name: ")
                students[sid]["age"] = input("Enter new age: ")
                students[sid]["marks"] = float(input("Enter new marks: "))
                print("Student updated")
            else:
                print("Student not found")

        elif choice == "5":
            sid = input("Enter student ID: ")

            if sid in students:
                del students[sid]
                print("Student deleted")
            else:
                print("Student not found")

        elif choice == "6":
            break

        else:
            print("Invalid choice")


# ============================================================
# 37. BANK ACCOUNT MANAGEMENT
# ============================================================

def q37():
    account = None

    while True:
        print("\n1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Display Account Details")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            if account is not None:
                print("Account already exists")
                continue

            acc_no = input("Enter account number: ")
            name = input("Enter account holder name: ")
            balance = float(input("Enter opening balance: "))

            if balance < 0:
                print("Invalid balance")
                continue

            account = {
                "number": acc_no,
                "name": name,
                "balance": balance
            }

            print("Account created successfully")

        elif choice in ["2", "3", "4", "5"]:

            if account is None:
                print("Create account first")
                continue

            if choice == "2":
                amount = float(input("Enter deposit amount: "))

                if amount > 0:
                    account["balance"] += amount
                    print("Money deposited")
                else:
                    print("Invalid amount")

            elif choice == "3":
                amount = float(input("Enter withdrawal amount: "))

                if amount <= 0:
                    print("Invalid amount")
                elif amount <= account["balance"]:
                    account["balance"] -= amount
                    print("Money withdrawn")
                else:
                    print("Insufficient balance")

            elif choice == "4":
                print("Balance:", account["balance"])

            elif choice == "5":
                print("Account Details:", account)

        elif choice == "6":
            break

        else:
            print("Invalid choice")


# ============================================================
# 38. EMPLOYEE SALARY MANAGEMENT
# ============================================================

def q38():
    employees = []

    while True:
        print("\n1. Add Employee")
        print("2. Display Salary Details")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            emp_id = input("Enter employee ID: ")
            name = input("Enter employee name: ")
            basic = float(input("Enter basic salary: "))
            allowance = float(input("Enter allowances: "))
            deduction = float(input("Enter deductions: "))

            if basic < 0 or allowance < 0 or deduction < 0:
                print("Invalid salary amount")
                continue

            gross = basic + allowance
            net = gross - deduction

            employee = {
                "ID": emp_id,
                "Name": name,
                "Basic Salary": basic,
                "Allowance": allowance,
                "Gross Salary": gross,
                "Deduction": deduction,
                "Net Salary": net
            }

            employees.append(employee)
            print("Employee added successfully")

        elif choice == "2":
            for emp in employees:
                print("\nEmployee Details:")
                for key, value in emp.items():
                    print(key, ":", value)

        elif choice == "3":
            break

        else:
            print("Invalid choice")


# ============================================================
# 39. LIBRARY MANAGEMENT SYSTEM
# ============================================================

def q39():
    books = {}

    while True:
        print("\n1. Add Book")
        print("2. Display Available Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Search Book")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            book_id = input("Enter book ID: ")

            if book_id in books:
                print("Book ID already exists")
                continue

            title = input("Enter book title: ")
            author = input("Enter author name: ")

            books[book_id] = {
                "title": title,
                "author": author,
                "available": True
            }

            print("Book added successfully")

        elif choice == "2":
            for bid, book in books.items():
                if book["available"]:
                    print(bid, book)

        elif choice == "3":
            bid = input("Enter book ID: ")

            if bid in books and books[bid]["available"]:
                books[bid]["available"] = False
                print("Book issued successfully")
            else:
                print("Book not available or not found")

        elif choice == "4":
            bid = input("Enter book ID: ")

            if bid in books and not books[bid]["available"]:
                books[bid]["available"] = True
                print("Book returned successfully")
            else:
                print("Invalid book ID or book not issued")

        elif choice == "5":
            title = input("Enter book title: ").lower()
            found = False

            for bid, book in books.items():
                if title in book["title"].lower():
                    print(bid, book)
                    found = True

            if not found:
                print("Book not found")

        elif choice == "6":
            break

        else:
            print("Invalid choice")


# ============================================================
# 40. TASK MANAGEMENT APPLICATION
# ============================================================

def q40():
    tasks = {}

    while True:
        print("\n1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Completed")
        print("6. Show Completed Tasks")
        print("7. Show Pending Tasks")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            task_id = input("Enter task ID: ")

            if task_id in tasks:
                print("Task ID already exists")
                continue

            name = input("Enter task name: ")

            tasks[task_id] = {
                "name": name,
                "status": "Pending"
            }

            print("Task added successfully")

        elif choice == "2":
            for tid, task in tasks.items():
                print(tid, task)

        elif choice == "3":
            tid = input("Enter task ID: ")

            if tid in tasks:
                tasks[tid]["name"] = input("Enter new task name: ")
                print("Task updated")
            else:
                print("Task not found")

        elif choice == "4":
            tid = input("Enter task ID: ")

            if tid in tasks:
                del tasks[tid]
                print("Task deleted")
            else:
                print("Task not found")

        elif choice == "5":
            tid = input("Enter task ID: ")

            if tid in tasks:
                tasks[tid]["status"] = "Completed"
                print("Task completed")
            else:
                print("Task not found")

        elif choice == "6":
            for tid, task in tasks.items():
                if task["status"] == "Completed":
                    print(tid, task)

        elif choice == "7":
            for tid, task in tasks.items():
                if task["status"] == "Pending":
                    print(tid, task)

        elif choice == "8":
            break

        else:
            print("Invalid choice")


# CALL THE PROGRAM YOU WANT TO RUN BELOW:

q1()
