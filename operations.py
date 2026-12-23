# operations.py — save and run with Ctrl+F5
# ============================================
# NUMPY OPERATIONS
# ============================================


import numpy as np       # always import at the top of every NumPy file


# ============================================
# PART 1 — ELEMENT-WISE ARITHMETIC OPERATIONS
# ============================================

# In a Python list, you CANNOT do maths directly on the list
# You have to write a loop and process each element one by one
# In NumPy, arithmetic applies to EVERY element AUTOMATICALLY — no loop needed
# This is called ELEMENT-WISE OPERATION or VECTORIZED OPERATION

# ── SCALAR OPERATIONS — one array + one number ──
# A scalar means a single number (not an array)
# When you do arr + 5 → NumPy adds 5 to EVERY element

marks = np.array([45, 78, 92, 60, 55])     # Arjun's 5 subject marks

print(marks + 5)     # prints: [50 83 97 65 60]  ← added 5 to each mark (grace marks)
print(marks - 5)     # prints: [40 73 87 55 50]  ← subtracted 5 from each
print(marks * 2)     # prints: [ 90 156 184 120 110]  ← doubled every mark
print(marks / 2)     # prints: [22.5 39.  46.  30.  27.5] ← divided each by 2
print(marks ** 2)    # prints: [2025 6084 8464 3600 3025] ← squared each mark

# NOTE: division always returns float values (see the dots: 22.5, 39., 46.)
# All other operations keep integer type when both inputs are integers


# ── ARRAY-TO-ARRAY OPERATIONS — two arrays of the SAME shape ──
# When you add/multiply two arrays → corresponding positions are combined
# Position 0 of array1 pairs with Position 0 of array2, and so on

maths_marks   = np.array([78, 65, 90, 55, 72])   # 5 students' Maths marks
science_marks = np.array([82, 70, 88, 60, 68])   # 5 students' Science marks

total_marks = maths_marks + science_marks         # adds position by position
print(total_marks)
# prints: [160 135 178 115 140]
# 78+82=160, 65+70=135, 90+88=178, 55+60=115, 72+68=140

difference  = science_marks - maths_marks         # subtracts position by position
print(difference)
# prints: [4 5 -2 5 -4]

product     = maths_marks * science_marks         # multiplies position by position
print(product)
# prints: [6396 4550 7920 3300 4896]

# IMPORTANT: both arrays MUST have the same shape for this to work
# maths_marks has shape (5,) and science_marks has shape (5,) → same → works fine
# If shapes are different → NumPy gives a ValueError


# ── PRACTICAL EXAMPLE — calculating percentage ──

total    = np.array([445, 390, 500, 418, 460])    # 5 students' total marks out of 500
percent  = (total / 500) * 100                    # calculate percentage in one line
print(percent)
# prints: [89.  78.  100.  83.6  92. ]
# No loop — one formula applied to all 5 students at once


# ============================================
# PART 2 — STATISTICAL / AGGREGATION FUNCTIONS
# ============================================

# These functions take an ENTIRE array and give back ONE summary value
# Used constantly in data analytics to understand your data at a glance

student_marks = np.array([45, 78, 92, 60, 55, 83, 70, 49, 91, 66])
# 10 students' marks — let us analyze this data

print(np.sum(student_marks))      # prints: 689  → total of all marks added together
print(np.min(student_marks))      # prints: 45   → lowest mark in the array
print(np.max(student_marks))      # prints: 92   → highest mark in the array
print(np.mean(student_marks))     # prints: 68.9 → average (sum ÷ count)
print(np.median(student_marks))   # prints: 68.0 → middle value when sorted
print(np.std(student_marks))      # prints: standard deviation (how spread out the marks are)

# WHAT IS MEDIAN?
# Sort the array: [45, 49, 55, 60, 66, 78, 83, 91, 92]
# With 10 elements, median = average of the 5th and 6th values = (66+70)/2 = 68.0

# WHAT IS STANDARD DEVIATION?
# Measures how far marks are spread from the average
# Low std → marks are close together (consistent students)
# High std → marks are very spread out (some very high, some very low)


# ── AGGREGATIONS ON 2D ARRAYS — with axis ──

# For 2D arrays, you can apply aggregations ROW-WISE or COLUMN-WISE
# This is controlled by the 'axis' parameter

# axis=0  → collapse downward (goes through all ROWS) → result per COLUMN
# axis=1 → collapse across (goes through all COLUMNS) → result per ROW

class_marks = np.array([
    [78, 65, 90],    # row 0 → Arjun's marks in Maths, Science, English
    [55, 82, 70],    # row 1 → Priya's marks
    [91, 74, 68]     # row 2 → Kavitha's marks
])

# No axis → treats the entire 2D array as one flat list → single answer
print(np.sum(class_marks))               # prints: 673  → grand total of all 9 marks

# axis=0 → compresses ROWS → gives total per COLUMN (per subject)
print(np.sum(class_marks, axis=0))
# prints: [224 221 228]
# Maths total → 78+55+91=224
# Science total → 65+82+74=221
# English total → 90+70+68=228
# Useful → "What is the total class score in each subject?"
 
# axis=1 → compresses COLUMNS → gives total per ROW (per student)
print(np.sum(class_marks, axis=1))
# prints: [233 207 233]
# Arjun's total   → 78+65+90=233
# Priya's total   → 55+82+70=207
# Kavitha's total → 91+74+68=233
# Useful → "What is each student's total score?"

# MEMORY TRICK for axis:
# axis=0 → think DOWN the ROWS  → result per column
# axis=1 → think ACROSS columns → result per row

# You can use axis with any aggregation function
print(np.mean(class_marks, axis=0))    # average per subject
print(np.mean(class_marks, axis=1))    # average per student
print(np.max(class_marks, axis=1))     # highest mark per student


# ============================================
# PART 3 — MATHEMATICAL FUNCTIONS (ufuncs)
# ============================================

# NumPy comes with hundreds of built-in mathematical functions
# These are called UNIVERSAL FUNCTIONS or UFUNCS
# They apply to EVERY element in the array — no loop needed
# That is what makes them "universal" — they work on any shape of array

prices = np.array([100, 400, 900, 1600, 2500])   # product prices in Rs

# np.sqrt() → square root of every element
print(np.sqrt(prices))
# prints: [10. 20. 30. 40. 50.]

# np.abs() → absolute value (removes negative sign) — useful for difference calculations
losses = np.array([-250, 150, -80, 320, -100])   # profit/loss values
print(np.abs(losses))
# prints: [250 150  80 320 100]  ← all negatives become positive


# ── ROUNDING FUNCTIONS ──

raw_percentages = np.array([78.456, 92.134, 65.789, 88.501])

print(np.round(raw_percentages, 1))    # prints: [78.5 92.1 65.8 88.5]  ← 1 decimal
print(np.floor(raw_percentages))       # prints: [78. 92. 65. 88.]  ← always rounds DOWN
print(np.ceil(raw_percentages))        # prints: [79. 93. 66. 89.]  ← always rounds UP

# np.floor → takes the integer part (78.9 → 78) — always goes lower
# np.ceil  → goes to the next integer  (78.1 → 79) — always goes higher


# ============================================
# PART 4 — COMPARISON OPERATIONS
# ============================================

# You can compare every element in an array to a value
# The result is a BOOLEAN ARRAY — each position is True or False
# This is the foundation of filtering data (covered in indexing.py)

marks = np.array([45, 78, 92, 33, 60, 55, 88, 29])

print(marks > 60)
# prints: [False  True  True False False False  True False]
# True means that student scored MORE than 60

print(marks >= 50)
# prints: [False  True  True False  True  True  True False]
# True means 50 or above (pass mark check)

print(marks == 78)
# prints: [False  True False False False False False False]
# True only at positions where mark equals exactly 78

print(marks != 45)
# prints: [False  True  True  True  True  True  True  True]
# True everywhere EXCEPT where mark equals 45

# WHY IS THIS USEFUL?
# → You can use these True/False results to FILTER the array
# → "Give me only the marks where this is True"
# → Covered in detail in indexing.py under Boolean Indexing


# ── COMBINING TWO CONDITIONS ──

# Use & for AND — both conditions must be True
# Use | for OR  — at least one condition must be True
# IMPORTANT: wrap each condition in its own parentheses ()

marks = np.array([45, 78, 92, 33, 60, 55, 88, 29])

# Find marks that are between 50 and 80 (both conditions must be true)
print((marks >= 50) & (marks <= 80))
# prints: [False  True False False  True  True False False]

# Find marks that are either below 40 OR above 85
print((marks < 40) | (marks > 85))
# prints: [False False  True  True False False  True  True]

# COMMON MISTAKE: using 'and' or 'or' instead of '&' and '|'
# print((marks > 50) and (marks < 80))  → this gives a ValueError
# Always use &  and  |  for NumPy boolean operations
# Always wrap each condition in parentheses


# ============================================
# QUICK SUMMARY — WHAT YOU LEARNED HERE
# ============================================

# ELEMENT-WISE ARITHMETIC:
# arr + 5        → adds 5 to every element
# arr1 + arr2    → adds corresponding elements (arrays must be same shape)
# arr * 2        → multiplies every element by 2
# arr ** 2       → squares every element

# AGGREGATION FUNCTIONS (return one value):
# np.sum(arr)    → total of all elements
# np.min(arr)    → smallest element
# np.max(arr)    → largest element
# np.mean(arr)   → average value
# np.median(arr) → middle value
# np.std(arr)    → standard deviation (spread of data)

# AXIS PARAMETER (for 2D arrays):
# axis=0         → result per column (compress rows downward)
# axis=1         → result per row    (compress columns across)

# MATH UFUNCS (apply to every element):
# np.sqrt()      → square root
# np.abs()       → absolute value
# np.exp()       → e raised to power
# np.log()       → natural logarithm
# np.round()     → round to N decimals
# np.floor()     → always round down
# np.ceil()      → always round up

# COMPARISON OPERATIONS (return boolean array):
# arr > 5        → True/False per element
# arr == 5       → True/False per element
# (a > 5) & (a < 10) → AND condition
# (a < 5) | (a > 10) → OR condition
# Use & and | — NOT 'and' and 'or'

# NEXT FILE → indexing.py
# You will learn: how to ACCESS and FILTER specific elements from arrays
