# ==============================
# Q1. Find the second largest element in an array
# ==============================

arr = [10, 20, 4, 45, 99]
first = second = float('-inf')

for num in arr:
    if num > first:
        second = first
        first = num
    elif first > num > second:
        second = num

print("Q1:", second)


# ==============================
# Q2. Find pairs whose sum is equal to target
# ==============================

arr = [2, 4, 3, 5, 7, 8]
target = 7

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] + arr[j] == target:
            print("Q2:", arr[i], arr[j])


# ==============================
# Q3. Move all zeros to the end
# ==============================

arr = [0, 1, 0, 3, 12]
result = []

for num in arr:
    if num != 0:
        result.append(num)

zeros = len(arr) - len(result)
result.extend([0] * zeros)

print("Q3:", result)


# ==============================
# Q4. Find the missing number
# ==============================

arr = [1, 2, 4, 5, 6]
n = 6

total = n * (n + 1) // 2
missing = total - sum(arr)

print("Q4:", missing)


# ==============================
# Q5. Find duplicate elements
# ==============================

arr = [1, 2, 3, 2, 4, 5, 1]
seen = set()
duplicates = set()

for num in arr:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

print("Q5:", duplicates)


# ==============================
# Q6. Find the first non-repeating character
# ==============================

s = "swiss"

for ch in s:
    if s.count(ch) == 1:
        print("Q6:", ch)
        break


# ==============================
# Q7. Check whether two strings are anagrams
# ==============================

s1 = "listen"
s2 = "silent"

if len(s1) == len(s2):
    is_anagram = True

    for ch in s1:
        if s1.count(ch) != s2.count(ch):
            is_anagram = False
            break
else:
    is_anagram = False

print("Q7:", is_anagram)


# ==============================
# Q8. Merge two sorted arrays
# ==============================

a = [1, 3, 5]
b = [2, 4, 6]

i = 0
j = 0
result = []

while i < len(a) and j < len(b):
    if a[i] < b[j]:
        result.append(a[i])
        i += 1
    else:
        result.append(b[j])
        j += 1

result.extend(a[i:])
result.extend(b[j:])

print("Q8:", result)


# ==============================
# Q9. Rotate an array to the right by K positions
# ==============================

arr = [1, 2, 3, 4, 5]
k = 2

k = k % len(arr)
result = arr[-k:] + arr[:-k]

print("Q9:", result)


# ==============================
# Q10. Find the intersection of two arrays
# ==============================

a = [1, 2, 2, 3, 4]
b = [2, 2, 4, 5]

result = []

for num in a:
    if num in b:
        result.append(num)
        b.remove(num)

print("Q10:", result)


# ==============================
# Q11. Find the maximum subarray sum (Kadane's Algorithm)
# ==============================

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current = arr[0]
maximum = arr[0]

for num in arr[1:]:
    current = max(num, current + num)
    maximum = max(maximum, current)

print("Q11:", maximum)


# ==============================
# Q12. Find the longest substring without repeating characters
# ==============================

s = "abcabcbb"
start = 0
longest = 0
seen = {}

for i, ch in enumerate(s):
    if ch in seen and seen[ch] >= start:
        start = seen[ch] + 1

    seen[ch] = i
    longest = max(longest, i - start + 1)

print("Q12:", longest)


# ==============================
# Q13. Find the longest common prefix
# ==============================

words = ["flower", "flow", "flight"]
prefix = words[0]

for word in words[1:]:
    while not word.startswith(prefix):
        prefix = prefix[:-1]

print("Q13:", prefix)


# ==============================
# Q14. Group anagrams together
# ==============================

words = ["eat", "tea", "tan", "ate", "nat", "bat"]
groups = {}

for word in words:
    key = ''.join(sorted(word))

    if key not in groups:
        groups[key] = []

    groups[key].append(word)

print("Q14:", list(groups.values()))


# ==============================
# Q15. Find the Kth largest element
# ==============================

arr = [3, 2, 1, 5, 6, 4]
k = 2

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] < arr[j]:
            arr[i], arr[j] = arr[j], arr[i]

print("Q15:", arr[k - 1])


# ==============================
# Q16. Check balanced parentheses
# ==============================

s = "{[()]}"
stack = []
pairs = {')': '(', '}': '{', ']': '['}
balanced = True

for ch in s:
    if ch in "({[":
        stack.append(ch)

    elif ch in ")}]":
        if not stack or stack[-1] != pairs[ch]:
            balanced = False
            break
        stack.pop()

if stack:
    balanced = False

print("Q16:", balanced)


# ==============================
# Q17. Find all subarrays with a given sum
# ==============================

arr = [1, 2, 3, 4, 5]
target = 5

for i in range(len(arr)):
    total = 0

    for j in range(i, len(arr)):
        total += arr[j]

        if total == target:
            print("Q17:", arr[i:j + 1])


# ==============================
# Q18. Merge overlapping intervals
# ==============================

intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
intervals.sort()

merged = []

for interval in intervals:
    if not merged or interval[0] > merged[-1][1]:
        merged.append(interval)
    else:
        merged[-1][1] = max(merged[-1][1], interval[1])

print("Q18:", merged)


# ==============================
# Q19. Search an element in a rotated sorted array
# ==============================

arr = [4, 5, 6, 7, 0, 1, 2]
target = 0

left = 0
right = len(arr) - 1
answer = -1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        answer = mid
        break

    if arr[left] <= arr[mid]:
        if arr[left] <= target < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1
    else:
        if arr[mid] < target <= arr[right]:
            left = mid + 1
        else:
            right = mid - 1

print("Q19:", answer)


# ==============================
# Q20. Find the longest consecutive sequence
# ==============================

arr = [100, 4, 200, 1, 3, 2]
numbers = set(arr)
longest = 0

for num in numbers:
    if num - 1 not in numbers:
        count = 1
        current = num

        while current + 1 in numbers:
            current += 1
            count += 1

        longest = max(longest, count)

print("Q20:", longest)


# ==============================
# Q21. Trapping Rain Water
# ==============================

height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

left = 0
right = len(height) - 1
left_max = 0
right_max = 0
water = 0

while left < right:
    if height[left] < height[right]:
        if height[left] >= left_max:
            left_max = height[left]
        else:
            water += left_max - height[left]
        left += 1
    else:
        if height[right] >= right_max:
            right_max = height[right]
        else:
            water += right_max - height[right]
        right -= 1

print("Q21:", water)


# ==============================
# Q22. Find median of two sorted arrays
# ==============================

a = [1, 3]
b = [2]

arr = sorted(a + b)
n = len(arr)

if n % 2 == 1:
    median = arr[n // 2]
else:
    median = (arr[n // 2 - 1] + arr[n // 2]) / 2

print("Q22:", median)


# ==============================
# Q23. Maximum product subarray
# ==============================

arr = [2, 3, -2, 4]

max_product = arr[0]
min_product = arr[0]
answer = arr[0]

for num in arr[1:]:
    if num < 0:
        max_product, min_product = min_product, max_product

    max_product = max(num, max_product * num)
    min_product = min(num, min_product * num)

    answer = max(answer, max_product)

print("Q23:", answer)


# ==============================
# Q24. Find the smallest missing positive number
# ==============================

arr = [3, 4, -1, 1]
numbers = set(arr)
missing = 1

while missing in numbers:
    missing += 1

print("Q24:", missing)


# ==============================
# Q25. Count subarrays with sum equal to K
# ==============================

arr = [1, 1, 1]
k = 2

prefix_sum = 0
count = 0
freq = {0: 1}

for num in arr:
    prefix_sum += num

    count += freq.get(prefix_sum - k, 0)

    freq[prefix_sum] = freq.get(prefix_sum, 0) + 1

print("Q25:", count)


# ==============================
# Q26. Longest Increasing Subsequence
# ==============================

arr = [10, 9, 2, 5, 3, 7, 101, 18]

dp = [1] * len(arr)

for i in range(len(arr)):
    for j in range(i):
        if arr[i] > arr[j]:
            dp[i] = max(dp[i], dp[j] + 1)

print("Q26:", max(dp))


# ==============================
# Q27. Coin Change - Minimum coins
# ==============================

coins = [1, 2, 5]
amount = 11

dp = [float('inf')] * (amount + 1)
dp[0] = 0

for coin in coins:
    for i in range(coin, amount + 1):
        dp[i] = min(dp[i], dp[i - coin] + 1)

if dp[amount] == float('inf'):
    print("Q27:", -1)
else:
    print("Q27:", dp[amount])


# ==============================
# Q28. Word Break Problem
# ==============================

s = "leetcode"
word_dict = ["leet", "code"]

dp = [False] * (len(s) + 1)
dp[0] = True

for i in range(1, len(s) + 1):
    for word in word_dict:
        if i >= len(word) and dp[i - len(word)]:
            if s[i - len(word):i] == word:
                dp[i] = True
                break

print("Q28:", dp[len(s)])


# ==============================
# Q29. Minimum number of jumps to reach the end
# ==============================

arr = [2, 3, 1, 1, 4]

if len(arr) <= 1:
    jumps = 0
elif arr[0] == 0:
    jumps = -1
else:
    jumps = 0
    current_end = 0
    farthest = 0
    possible = True

    for i in range(len(arr) - 1):
        farthest = max(farthest, i + arr[i])

        if i == current_end:
            if farthest == current_end:
                possible = False
                break

            jumps += 1
            current_end = farthest

            if current_end >= len(arr) - 1:
                break

    if not possible:
        jumps = -1

print("Q29:", jumps)


# ==============================
# Q30. Best time to buy and sell stock (multiple transactions)
# ==============================

prices = [7, 1, 5, 3, 6, 4]
profit = 0

for i in range(1, len(prices)):
    if prices[i] > prices[i - 1]:
        profit += prices[i] - prices[i - 1]

print("Q30:", profit)


# ==============================
# Q31. LRU Cache
# ==============================

from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1

        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


cache = LRUCache(2)
cache.put(1, 10)
cache.put(2, 20)
print("Q31:", cache.get(1))


# ==============================
# Q32. Min Stack
# ==============================

class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, value):
        self.stack.append(value)

        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)

    def pop(self):
        if self.stack:
            value = self.stack.pop()

            if value == self.min_stack[-1]:
                self.min_stack.pop()

            return value

    def get_min(self):
        return self.min_stack[-1]


ms = MinStack()
ms.push(5)
ms.push(2)
ms.push(8)

print("Q32:", ms.get_min())


# ==============================
# Q33. Number of Islands
# ==============================

grid = [
    ["1", "1", "0", "0"],
    ["1", "0", "0", "1"],
    ["0", "0", "1", "1"],
    ["0", "0", "0", "0"]
]

def dfs(grid, i, j):
    if (i < 0 or j < 0 or i >= len(grid)
            or j >= len(grid[0]) or grid[i][j] == "0"):
        return

    grid[i][j] = "0"

    dfs(grid, i + 1, j)
    dfs(grid, i - 1, j)
    dfs(grid, i, j + 1)
    dfs(grid, i, j - 1)


islands = 0

for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == "1":
            islands += 1
            dfs(grid, i, j)

print("Q33:", islands)


# ==============================
# Q34. Dijkstra's Shortest Path Algorithm
# ==============================

import heapq

graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}

dist = {node: float('inf') for node in graph}
dist[0] = 0

heap = [(0, 0)]

while heap:
    distance, node = heapq.heappop(heap)

    if distance > dist[node]:
        continue

    for neighbor, weight in graph[node]:
        new_distance = distance + weight

        if new_distance < dist[neighbor]:
            dist[neighbor] = new_distance
            heapq.heappush(heap, (new_distance, neighbor))

print("Q34:", dist)


# ==============================
# Q35. Detect cycle in a directed graph
# ==============================

graph = {
    0: [1],
    1: [2],
    2: [0],
    3: []
}

visited = set()
rec_stack = set()

def has_cycle(node):
    visited.add(node)
    rec_stack.add(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            if has_cycle(neighbor):
                return True
        elif neighbor in rec_stack:
            return True

    rec_stack.remove(node)
    return False


cycle = False

for node in graph:
    if node not in visited:
        if has_cycle(node):
            cycle = True
            break

print("Q35:", cycle)


# ==============================
# Q36. Topological Sort
# ==============================

from collections import deque

graph = {
    0: [1, 2],
    1: [3],
    2: [3],
    3: []
}

indegree = {node: 0 for node in graph}

for node in graph:
    for neighbor in graph[node]:
        indegree[neighbor] += 1

queue = deque()

for node in indegree:
    if indegree[node] == 0:
        queue.append(node)

result = []

while queue:
    node = queue.popleft()
    result.append(node)

    for neighbor in graph[node]:
        indegree[neighbor] -= 1

        if indegree[neighbor] == 0:
            queue.append(neighbor)

print("Q36:", result)


# ==============================
# Q37. N-Queens Problem
# ==============================

n = 4
board = [["." for _ in range(n)] for _ in range(n)]

def solve(row):
    if row == n:
        for line in board:
            print("".join(line))
        return True

    for col in range(n):
        safe = True

        for r in range(row):
            if (board[r][col] == "Q"
                    or (col - (row - r) >= 0
                        and board[r][col - (row - r)] == "Q")
                    or (col + (row - r) < n
                        and board[r][col + (row - r)] == "Q")):
                safe = False
                break

        if safe:
            board[row][col] = "Q"

            if solve(row + 1):
                return True

            board[row][col] = "."

    return False


print("Q37:")
solve(0)


# ==============================
# Q38. Generate all permutations
# ==============================

arr = [1, 2, 3]

def permute(nums, path, result):
    if len(path) == len(nums):
        result.append(path[:])
        return

    for num in nums:
        if num not in path:
            path.append(num)
            permute(nums, path, result)
            path.pop()


result = []
permute(arr, [], result)

print("Q38:", result)


# ==============================
# Q39. Serialize and Deserialize Binary Tree
# ==============================

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def serialize(root):
    if root is None:
        return "#"

    return (str(root.value) + "," +
            serialize(root.left) + "," +
            serialize(root.right))


def deserialize(data):
    values = iter(data.split(","))

    def build():
        value = next(values)

        if value == "#":
            return None

        node = Node(int(value))
        node.left = build()
        node.right = build()

        return node

    return build()


root = Node(1)
root.left = Node(2)
root.right = Node(3)

data = serialize(root)
new_root = deserialize(data)

print("Q39:", data)


# ==============================
# Q40. Lowest Common Ancestor in Binary Tree
# ==============================

def lowest_common_ancestor(root, p, q):
    if root is None or root == p or root == q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root

    return left if left else right


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

answer = lowest_common_ancestor(root, root.left.left, root.left.right)

print("Q40:", answer.value if answer else None)