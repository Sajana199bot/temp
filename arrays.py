# arrays.py — save and run with Ctrl+F5
# ============================================
# NUMPY ARRAYS
# ============================================


import numpy as np       # always import at the top of every NumPy file


# ============================================
# PART 1 — WHAT IS AN ndarray?
# ============================================

# ndarray = N-Dimensional Array
# This is the core data structure of NumPy — everything is built on this
# "N-Dimensional" means it can have 1 layer, 2 layers, 3 layers... any number of layers

# TWO STRICT RULES of ndarray:
# Rule 1 → HOMOGENEOUS: every element must be the SAME data type (all int OR all float)
# Rule 2 → STRUCTURED: it can be 1D (a single row), 2D (a table), 3D (a cube), etc.

# Think of it this way:
# 1D array  →  a single row of student marks        →  [45, 78, 92, 60]
# 2D array  →  a table (like an Excel sheet)        →  rows and columns
# 3D array  →  multiple tables stacked together     →  used in machine learning


# ── VISUALISING THE DIMENSIONS ──
arr_0d = np.array(42)
arr_1d = np.array([45, 78, 92, 60])              # 1D: one row — like a list
arr_2d = np.array([[45, 78], [92, 60]])           # 2D: rows and columns — like a table
arr_3d = np.array([[[1, 2], [3, 4]],
                   [[5, 6], [7, 8]]])             # 3D: multiple tables stacked
print(arr_0d)
print(arr_1d)    # prints: [45 78 92 60]
print(arr_2d)    # prints: [[45 78]
                 #           [92 60]]
print(arr_3d)    # prints a 3D structure


# ============================================
# PART 2 — DATA TYPES AND COERCION
# ============================================

# Because every element in a NumPy array MUST be the same type,
# when you mix types, NumPy automatically converts everything to ONE common type
# This is called TYPE COERCION — NumPy decides the safest type to use

# ── RULE 1: int + float → everything becomes float ──

arr = np.array([1, 2, 3.5])          # mixed: two ints, one float
print(arr)                           # prints: [1.  2.  3.5]  ← all became float
print(arr.dtype)                     # prints: float64

# WHY? A float can hold an integer (1 becomes 1.0) — no information is lost
# So NumPy safely converts int → float


# ── RULE 2: int/float + string → everything becomes string ──

arr2 = np.array([10, 20, "Arjun"])   # mixed: two ints, one string
print(arr2)                          # prints: ['10' '20' 'Arjun']  ← all became string
print(arr2.dtype)                    # prints: <U21 (unicode string type)

# WARNING: once values become strings, you CANNOT do maths on them anymore
# arr2 + 5  → will give an ERROR
# Always make sure your arrays contain ONLY numbers when doing data analytics


# ── RULE 3: int + bool → everything becomes int ──

arr3 = np.array([5, 10, True, False])  # mixed: ints and booleans
print(arr3)                            # prints: [ 5 10  1  0]  ← True=1, False=0
print(arr3.dtype)                      # prints: int64


# ── SPECIFYING DATA TYPE MANUALLY ──

marks = np.array([45, 78, 92], dtype=float)   # force all values to be float
print(marks)                                   # prints: [45. 78. 92.]
print(marks.dtype)                             # prints: float64

marks2 = np.array([45.7, 78.9, 92.1], dtype=int)  # force all to int — decimal cut off
print(marks2)                                       # prints: [45 78 92]  ← decimals removed
# NOTE: converting float to int does NOT round — it REMOVES the decimal part completely


# ============================================
# PART 3 — WAYS TO CREATE ARRAYS
# ============================================

# NumPy gives you many ways to create arrays
# Each method has a specific use case — learn them one by one


# ── METHOD 1: np.array() — from a Python list ──
# The most common way — pass your existing data as a list

student_marks = np.array([45, 78, 92, 60, 55])   # 1D array from a list
print(student_marks)                               # prints: [45 78 92 60 55]

# 2D array — pass a list of lists (each inner list = one row)
class_marks = np.array([
    [45, 78, 92],    # row 0 → student 1's marks in 3 subjects
    [60, 55, 88],    # row 1 → student 2's marks in 3 subjects
    [72, 91, 67]     # row 2 → student 3's marks in 3 subjects
])
print(class_marks)
# prints:
# [[45 78 92]
#  [60 55 88]
#  [72 91 67]]


# ── METHOD 2: np.zeros() — array filled with zeros ──
# Useful when you want to prepare an empty array and fill in values later

empty_marks  = np.zeros(5)            # 1D: 5 zeros
print(empty_marks)                    # prints: [0. 0. 0. 0. 0.]  ← float by default

empty_table  = np.zeros((3, 4))       # 2D: 3 rows, 4 columns — all zeros
print(empty_table)
# prints:
# [[0. 0. 0. 0.]
#  [0. 0. 0. 0.]
#  [0. 0. 0. 0.]]

# NOTE: the values show as 0. (with a dot) because the default type is float64


# ── METHOD 3: np.ones() — array filled with ones ──
# Same as zeros() but fills with 1.0 instead

attendance = np.ones(7)               # 1D: 7 ones — e.g. present for 7 days
print(attendance)                     # prints: [1. 1. 1. 1. 1. 1. 1.]

subject_weights = np.ones((2, 3))     # 2D: 2 rows, 3 columns — all ones
print(subject_weights)


# ── METHOD 4: np.arange() — evenly spaced values with a step ──
# Works exactly like Python's range() — but returns a NumPy array
# Syntax: np.arange(start, stop, step)
# IMPORTANT: the stop value is NOT included

roll_numbers = np.arange(1, 11)       # 1 to 10 (11 is NOT included), step=1 by default
print(roll_numbers)                   # prints: [ 1  2  3  4  5  6  7  8  9 10]

even_marks   = np.arange(0, 101, 10)  # 0, 10, 20, ... 100 (step of 10)
print(even_marks)                     # prints: [  0  10  20  30  40  50  60  70  80  90 100]

roll_numbers = np.arange(1, 11).reshape(2, 5)
print(roll_numbers)
# [[ 1  2  3  4  5]
#  [ 6  7  8  9 10]]

# COMPARE with Python's range():
# range(1, 11)     → produces integers one by one (not an array)
# np.arange(1, 11) → produces a NumPy array ready for maths


# ── METHOD 5: np.linspace() — evenly spaced values by COUNT ──
# Use when you know HOW MANY values you want, not the step size
# Syntax: np.linspace(start, stop, num)
# IMPORTANT: the stop value IS included (unlike arange)

percentages = np.linspace(0, 100, 5)  # exactly 5 values between 0 and 100
print(percentages)                     # prints: [  0.  25.  50.  75. 100.]

percentages = np.linspace(0, 1000, 6).reshape(2, 3)  # 6 values -> 2 rows x 3 cols
print(percentages)
# [[   0.  200.  400.]
#  [ 600.  800. 1000.]]

# WHEN TO USE arange vs linspace:
# np.arange   → you know the STEP SIZE (every 10 marks, every 2 days)
# np.linspace → you know HOW MANY POINTS (give me exactly 5 evenly spread values)


# ── METHOD 6: np.full() — fill with a specific value ──
# Creates an array of any shape filled entirely with a value you choose

fees = np.full(5, 1500)               # 1D: 5 elements, all set to 1500
print(fees)                           # prints: [1500 1500 1500 1500 1500]

grade_grid = np.full((3, 3), 250)       # 2D: 3x3 grid, all set to 0
print(grade_grid)


# ── METHOD 7: np.eye() — identity matrix ──
# Creates a square 2D array with 1s on the diagonal, 0s everywhere else
# Used in linear algebra and machine learning calculations

identity = np.eye(3)                  # 3x3 identity matrix
print(identity)
# prints:
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]


# ── METHOD 8: np.random — random arrays ──
# Used for testing, simulation, and machine learning experiments

# np.random.rand() → random FLOAT values between 0.0 and 1.0
random_floats = np.random.rand(20)
print(random_floats)                  # prints 4 random decimals (changes every run)

# np.random.randint(low, high, size) → random INTEGER values
# high is NOT included
dice_rolls = np.random.randint(1, 7, 5)   # 5 random dice rolls (1 to 6)
print(dice_rolls)                          # e.g. [3 6 1 4 2] (changes every run)

# random 2D array of integers (simulating marks of 3 students in 4 subjects)
random_marks = np.random.randint(35, 101, (3, 4))  # values between 35 and 100
print(random_marks)


# ============================================
# PART 4 — ARRAY ATTRIBUTES
# ============================================

# Once you create an array, NumPy gives you built-in PROPERTIES to understand its structure
# These are called ATTRIBUTES — you access them using a DOT (no brackets needed)
# Think of attributes as questions you can ask the array about itself

arr = np.array([[45, 78, 92],
                [60, 55, 88]])         # a 2D array: 2 rows, 3 columns

# ── .ndim → How many dimensions does this array have? ──

print(arr.ndim)                        # prints: 2  (it is a 2D array)

arr_1d = np.array([10, 20, 30])
print(arr_1d.ndim)                     # prints: 1  (it is a 1D array)


# ── .shape → What are the dimensions? (rows × columns) ──

print(arr.shape)                       # prints: (2, 3)  → 2 rows, 3 columns

print(arr_1d.shape)                    # prints: (3,)    → 3 elements, no columns
# NOTE: (3,) means 1D with 3 elements — the comma after 3 is how Python shows a 1-item tuple
# It does NOT mean 3 rows and 1 column — it means there is only ONE dimension


# ── .size → How many TOTAL elements are there? ──

print(arr.size)                        # prints: 6  (2 rows × 3 columns = 6 total)
print(arr_1d.size)                     # prints: 3  (3 elements)


# ── .dtype → What data type are the elements? ──

print(arr.dtype)                       # prints: int64   (whole numbers)

float_arr = np.array([45.5, 78.0, 92.3])
print(float_arr.dtype)                 # prints: float64 (decimal numbers)

name_arr = np.array(["Arjun", "Priya", "Kavitha"])
print(name_arr.dtype)                  # prints: <U6     (text / unicode string)


# ── .itemsize → How many bytes does ONE element use? ──

print(arr.itemsize)                    # prints: 8  (int64 uses 8 bytes per element)
# This tells you the memory used per single element


# ── .nbytes → Total memory used by the entire array ──

print(arr.nbytes)                      # prints: 48  (6 elements × 8 bytes = 48 bytes)
# nbytes = size × itemsize


# ── ALL ATTRIBUTES TOGETHER — quick check ──

student_data = np.array([
    [45, 78, 92, 60],    # Arjun's marks in 4 subjects
    [72, 55, 88, 91],    # Priya's marks
    [65, 83, 70, 49]     # Kavitha's marks
])

print("Shape    :", student_data.shape)      # (3, 4)  → 3 students, 4 subjects
print("Ndim     :", student_data.ndim)       # 2       → it is a 2D array
print("Size     :", student_data.size)       # 12      → 12 total marks
print("Dtype    :", student_data.dtype)      # int64   → all whole numbers
print("Itemsize :", student_data.itemsize)   # 8       → 8 bytes per element
print("Nbytes   :", student_data.nbytes)     # 96      → 12 × 8 = 96 bytes total


# ============================================
# QUICK SUMMARY — WHAT YOU LEARNED HERE
# ============================================

# ndarray        → N-Dimensional Array — core structure of NumPy
# Homogeneous    → all elements must be the same data type
# Coercion       → NumPy auto-converts: int+float→float, int+string→string
# dtype=         → you can force a specific data type when creating

# CREATION METHODS:
# np.array([])       → from a Python list
# np.zeros()         → filled with 0s
# np.ones()          → filled with 1s
# np.arange()        → range with step size (stop NOT included)
# np.linspace()      → exact number of points (stop IS included)
# np.full()          → filled with a specific value
# np.eye()           → identity matrix (1s on diagonal)
# np.random.rand()   → random floats 0 to 1
# np.random.randint()→ random integers

# ATTRIBUTES (use dot notation — no brackets):
# .ndim     → number of dimensions
# .shape    → (rows, columns) tuple
# .size     → total number of elements
# .dtype    → data type of elements
# .itemsize → bytes per element
# .nbytes   → total memory used

