# indexing.py — save and run with Ctrl+F5
# ============================================
# NUMPY INDEXING AND SLICING
# ============================================


import numpy as np       # always import at the top of every NumPy file


# INDEXING  → accessing ONE specific element at a known position
# SLICING   → accessing a RANGE of elements from a start to an end
# FILTERING → accessing elements that SATISFY a condition (e.g. marks > 60)

# All three concepts together allow you to pick out EXACTLY the data you need
# This is used constantly in data analytics — you rarely work with an entire dataset


# ============================================
# PART 1 — INDEXING IN 1D ARRAYS
# ============================================

# Index positions start from 0 — exactly like Python lists
# You access an element using square brackets: arr[index]

marks = np.array([45, 78, 92, 60, 55, 83])
#                  [0] [1] [2] [3] [4] [5]   ← index numbers

print(marks[0])    # prints: 45  ← first element (index 0)
print(marks[2])    # prints: 92  ← third element (index 2)
print(marks[5])    # prints: 83  ← sixth element (index 5)

# ── NEGATIVE INDEXING — counting from the END ──
# -1 means the last element, -2 means second from last, and so on

print(marks[-1])   # prints: 83  ← last element
print(marks[-2])   # prints: 55  ← second from last
print(marks[-3])   # prints: 60  ← third from last

# Negative indexing is useful when you want the last few values
# and you do NOT know the exact length of the array

# ── MODIFYING A VALUE USING INDEX ──

marks[5] = 50                  # update the first element from 45 to 50
print(marks)                   # prints: [50 78 92 60 55 83]  ← 45 is now 50


# ============================================
# PART 2 — SLICING IN 1D ARRAYS
# ============================================

# Slicing extracts a RANGE of elements
# Syntax: arr[start : stop : step]
# RULE: start is INCLUDED, stop is NOT INCLUDED

marks = np.array([45, 78, 92, 60, 55, 83, 70])
#                  [0] [1] [2] [3] [4] [5] [6]

print(marks[1:4])   # prints: [78 92 60]  ← index 1, 2, 3 (4 is NOT included)
print(marks[0:3])   # prints: [45 78 92]  ← index 0, 1, 2 (3 is NOT included)
print(marks[4:])    # prints: [55 83 70]  ← from index 4 to the END
print(marks[:3])    # prints: [45 78 92]  ← from the START up to (not including) index 3
print(marks[:])     # prints: [45 78 92 60 55 83 70]  ← entire array

# ── SLICING WITH A STEP ──

print(marks[::2])   # prints: [45 92 55 70]  ← every 2nd element (index 0, 2, 4, 6)
print(marks[1::2])  # prints: [78 60 83]     ← starting at index 1, every 2nd element
print(marks[::-1])  # prints: [70 83 55 60 92 78 45]  ← REVERSED array

# marks[::-1] is a very common trick to reverse a NumPy array
# Step of -1 means go backwards through the array


# ── THE STOP IS NOT INCLUDED — ALWAYS REMEMBER THIS ──

prices = np.array([100, 250, 380, 500, 120, 460])
print(prices[1:3])   # prints: [250 380]  ← index 1 and 2 only — index 3 (500) is NOT included
# Think of it as: "start at index 1, stop BEFORE index 3"


# ── SLICING GIVES A VIEW — NOT A COPY ──

original = np.array([10, 20, 30, 40, 50])
sliced   = original[1:4]        # get index 1, 2, 3

sliced[0] = 99                  # modify the first element of the slice

print(original)   # prints: [10 99 30 40 50]  ← ORIGINAL WAS ALSO CHANGED!
print(sliced)     # prints: [99 30 40]

# WHY? NumPy slices are VIEWS — they point to the same memory as the original
# Changing the slice changes the original too
# This is different from Python lists where slicing creates a new copy

# ── HOW TO GET A TRUE INDEPENDENT COPY ──

original2 = np.array([10, 20, 30, 40, 50])
copied    = original2[1:4].copy()     # .copy() creates a separate, independent copy

copied[0] = 99                        # modify the copy

print(original2)   # prints: [10 20 30 40 50]  ← original is SAFE — not changed
print(copied)      # prints: [99 30 40]         ← only the copy changed

# RULE: If you need to modify sliced data WITHOUT affecting the original → use .copy()
# If you just want to read the data (no modifications) → slice is fine


# ============================================
# PART 3 — INDEXING IN 2D ARRAYS
# ============================================

# In a 2D array, every element has TWO coordinates: ROW and COLUMN
# Syntax: arr[row, column]   OR   arr[row][column]
# Always think of it as: arr[which row, which column]

class_marks = np.array([
    [78, 65, 90],    # row 0 → Arjun's marks:   Maths=78, Science=65, English=90
    [60, 82, 55],    # row 1 → Priya's marks:   Maths=60, Science=82, English=55
    [91, 74, 83]     # row 2 → Kavitha's marks: Maths=91, Science=74, English=83
])

#           col:   0    1    2
# row 0 →       [ 78,  65,  90 ]
# row 1 →       [ 60,  82,  55 ]
# row 2 →       [ 91,  74,  83 ]

print(class_marks[0, 0])    # prints: 78  ← row 0, col 0 → Arjun's Maths mark
print(class_marks[1, 2])    # prints: 55  ← row 1, col 2 → Priya's English mark
print(class_marks[2, 1])    # prints: 74  ← row 2, col 1 → Kavitha's Science mark
print(class_marks[0, -1])   # prints: 90  ← row 0, last column → Arjun's English mark
print(class_marks[-1, -1])  # prints: 83  ← last row, last column → Kavitha's English mark

# ── ACCESSING AN ENTIRE ROW ──

print(class_marks[1])        # prints: [60 82 55]  ← Priya's all subject marks
print(class_marks[1, :])     # prints: [60 82 55]  ← same thing — row 1, ALL columns
# The colon (:) means "all" — arr[1, :] means row 1, all columns

# ── ACCESSING AN ENTIRE COLUMN ──

print(class_marks[:, 0])     # prints: [78 60 91]  ← ALL rows, column 0 → everyone's Maths
print(class_marks[:, 2])     # prints: [90 55 83]  ← ALL rows, column 2 → everyone's English
# arr[:, 0] means all rows (:), column 0

print(class_marks[1:2, 0:1])
# ===================================== =======
# PART 4 — SLICING IN 2D ARRAYS
# ============================================

# You can slice BOTH rows and columns at the same time
# Syntax: arr[row_start:row_stop, col_start:col_stop]
# Same rule: stop position is NOT included

marks = np.array([
    [10, 20, 30, 40],    # row 0
    [50, 60, 70, 80],    # row 1
    [90, 100, 110, 120]  # row 2
])

# ── SELECTING SPECIFIC ROWS ──

print(marks[0:2, :])     # prints first 2 rows (row 0 and row 1), all columns
# [[10  20  30  40]
#  [50  60  70  80]]

# ── SELECTING SPECIFIC COLUMNS ──

print(marks[:, 1:3])     # prints all rows, columns 1 and 2 (col 3 NOT included)
# [[ 20  30]
#  [ 60  70]
#  [100 110]]

# ── SELECTING A SUB-BLOCK (rows AND columns together) ──

print(marks[0:2, 1:3])  # rows 0 and 1, columns 1 and 2
# [[ 20  30]
#  [ 60  70]]

# ── PRACTICAL EXAMPLE — extracting specific student data ──

student_data = np.array([
    [45, 78, 92, 60],    # row 0 → Arjun
    [72, 55, 88, 91],    # row 1 → Priya
    [65, 83, 70, 49],    # row 2 → Kavitha
    [88, 91, 76, 84]     # row 3 → Ravi
])
# Columns: [Maths, Science, English, Social]

# Get first 2 students (rows 0 and 1), all subjects
print(student_data[0:2, :])

# Get all students, only Maths and Science (columns 0 and 1)
print(student_data[:, 0:2])

# Get middle 2 students (rows 1 and 2), last 2 subjects (columns 2 and 3)
print(student_data[1:3, 2:4])


# ============================================
# PART 5 — BOOLEAN INDEXING (FILTERING)
# ============================================

# Boolean indexing lets you pick elements based on a CONDITION
# Step 1 → create a True/False array using a condition
# Step 2 → use that True/False array as an index → gives back only the True positions

# This is the MOST POWERFUL indexing technique in NumPy
# Used constantly in data analytics — "give me only the data that meets this criteria"

marks = np.array([45, 78, 92, 33, 60, 55, 88, 29])

# ── Step 1: condition gives a boolean array ──
condition = marks >= 50                # check each element: is it 50 or above?
print(condition)
# prints: [False  True  True False  True  True  True False]

# ── Step 2: use the condition to FILTER the array ──
passed = marks[condition]              # give me only the elements where condition is True
print(passed)
# prints: [78 92 60 55 88]  ← only the marks that are 50 or above

# ── You can also write it in ONE line ──
print(marks[marks >= 50])              # same result — [78 92 60 55 88]

# ── More filtering examples ──

print(marks[marks > 80])               # prints: [92 88]      ← distinction marks
print(marks[marks < 40])               # prints: [33 29]      ← students who failed badly
print(marks[marks == 60])              # prints: [60]         ← exact match
print(marks[marks != 45])             # prints: [78 92 33 60 55 88 29]  ← everyone except 45


# ── FILTERING 1D PRICE DATA — real-world example ──

prices = np.array([120, 450, 85, 310, 95, 500, 200, 180])

expensive = prices[prices > 200]       # products costing more than Rs 200
print(expensive)                       # prints: [450 310 500]

affordable = prices[prices <= 150]     # products within budget of Rs 150
print(affordable)                      # prints: [120  85  95]


# ── COMBINING TWO CONDITIONS ──
# Use & for AND   → both conditions must be True
# Use | for OR    → at least one must be True
# ALWAYS wrap each condition in its own parentheses ()

marks = np.array([45, 78, 92, 33, 60, 55, 88, 29])

# Marks between 50 and 80 (first class — not distinction, not fail)
first_class = marks[(marks >= 50) & (marks <= 80)]
print(first_class)
# prints: [78 60 55]

# Marks either below 35 (fail) or above 85 (distinction)
extreme = marks[(marks < 35) | (marks > 85)]
print(extreme)
# prints: [92 33 88 29]

# Real-world: products between Rs 100 and Rs 400
prices = np.array([120, 450, 85, 310, 95, 500, 200, 180])
mid_range = prices[(prices >= 100) & (prices <= 400)]
print(mid_range)
# prints: [120 310 200 180]

# COMMON MISTAKE — using 'and'/'or' instead of '&'/'|'
# print(marks[(marks > 50) and (marks < 80)])  → ValueError — will NOT work
# Always use &  and  |  with NumPy conditions


# ── BOOLEAN INDEXING ON 2D ARRAYS ──

student_data = np.array([
    [45, 78, 92],    # Arjun
    [33, 55, 48],    # Priya
    [72, 91, 88],    # Kavitha
    [29, 41, 55]     # Ravi
])

# Get ALL marks that are above 60 (regardless of student or subject)
print(student_data[student_data > 60])
# prints: [78 92 72 91 88]  ← all values above 60 returned as a 1D flat array


# ============================================
# PART 6 — FANCY INDEXING
# ============================================

# Fancy indexing = passing a LIST of index positions to pick specific elements
# Different from slicing which gives a CONTINUOUS range
# Fancy indexing lets you pick any positions — they do NOT need to be next to each other

marks = np.array([45, 78, 92, 60, 55, 83, 70])
#                  [0] [1] [2] [3] [4] [5] [6]

print(marks[[3, 0, 5]])
# print(marks[5])

# Pick elements at index 0, 2, and 5
print(marks[[0, 2, 5]])     # prints: [45 92 83]  ← positions 0, 2, 5 picked

# Pick elements in a custom order — you choose the order
print(marks[[5, 0, 3]])     # prints: [83 45 60]  ← out of order selection is fine

# Useful when you have a list of specific student roll numbers to look up
roll_numbers = np.array([101, 102, 103, 104, 105, 106, 107])
# Roll numbers of 3 specific students you want to look up: index 1, 4, 6
selected_rolls = roll_numbers[[1, 4, 6]]
print(selected_rolls)       # prints: [102 105 107]


# ── FANCY INDEXING ON 2D ARRAYS — selecting specific ROWS ──

student_data = np.array([
    [45, 78, 92],    # row 0 → Arjun
    [72, 55, 88],    # row 1 → Priya
    [65, 83, 70],    # row 2 → Kavitha
    [88, 91, 76]     # row 3 → Ravi
])

# Select row 0 and row 2 (Arjun and Kavitha only)
print(student_data[[0, 2]])
# prints:
# [[45 78 92]
#  [65 83 70]] 

# Select row 1 and row 3 (Priya and Ravi only)
print(student_data[[1, 3]])
# prints:
# [[72 55 88]
#  [88 91 76]]


# fancy indexing in 2D

arr = np.array([[10,20,30,40],
              [50,60,70,80],
              [90,100,110,120]])

rows = [0, 2, 1]
cols = [1, 3, 0]

result = arr [[0, 1, 2], [1, 3, 0]]
# result = arr[rows, cols]   # → [20, 80, 90]
# print(result)
print(arr[[2, 0]])
print(arr[:, [0, 3]])



# ============================================
# QUICK SUMMARY — WHAT YOU LEARNED HERE
# ============================================

# INDEXING (1D):
# arr[0]          → first element
# arr[-1]         → last element
# arr[2]          → element at index 2

# SLICING (1D):
# arr[1:4]        → index 1, 2, 3  (4 NOT included)
# arr[:3]         → from start to index 2
# arr[2:]         → from index 2 to end
# arr[::2]        → every 2nd element
# arr[::-1]       → reversed array
# arr[1:4].copy() → independent copy (does NOT affect original)

# INDEXING (2D):
# arr[1, 2]       → row 1, column 2
# arr[0, :]       → entire first row
# arr[:, 0]       → entire first column

# SLICING (2D):
# arr[0:2, :]     → first 2 rows, all columns
# arr[:, 1:3]     → all rows, columns 1 and 2
# arr[0:2, 1:3]   → first 2 rows AND columns 1 and 2

# BOOLEAN INDEXING:
# arr[arr > 60]              → all elements greater than 60
# arr[(arr >= 50) & (arr <= 80)] → between 50 and 80 (use & NOT 'and')
# arr[(arr < 35) | (arr > 85)]   → below 35 OR above 85 (use | NOT 'or')

# FANCY INDEXING:
# arr[[0, 2, 5]]   → elements at positions 0, 2, and 5 (non-continuous selection)
# arr[[0, 2]]      → rows 0 and 2 of a 2D array

# ── COMMON MISTAKES TO AVOID ──
# Mistake 1 → arr[1:4] does NOT include index 4 — stop is never included
# Mistake 2 → slice is a VIEW — modifying it changes the original → use .copy()
# Mistake 3 → use & and | for conditions — NOT 'and' and 'or'
# Mistake 4 → always wrap each condition in () when combining → (arr > 5) & (arr < 10)

