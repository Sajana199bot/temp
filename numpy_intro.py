# numpy_intro.py — save and run with Ctrl+F5
# ============================================
# INTRODUCTION TO NUMPY
# ============================================


# NumPy stands for NUMERICAL PYTHON
# It is a Python library built specifically for working with large collections of numbers
# Created in 2005 by Travis Oliphant — it is the backbone of all data science in Python


# You already know Python lists can store numbers
# But Python lists were NOT built for maths — they are slow and limited
# NumPy's array was built ONLY for maths — faster, smarter, more powerful


# ── WHY DO WE NEED NUMPY? ──

# Imagine you have the marks of 10,000 students
# You want to find the average, highest mark, lowest mark
# With a Python list → you would write a loop → SLOW
# With NumPy        → one single line     → 50x FASTER

# NumPy uses C language internally → that is why it is so fast
# Python itself is slower because it checks each element type at runtime
# NumPy skips those checks — all elements are the same type → instant computation


# ── WHERE WILL YOU USE NUMPY? ──

# Data Analytics  → process thousands of rows of student/sales/hospital data
# Machine Learning → build datasets and run calculations for ML models
# Science          → mathematical and engineering computations


# ============================================
# STEP 1 — INSTALL NUMPY
# ============================================

# Run this ONCE in your terminal / command prompt (NOT inside the .py file)
# pip install numpy

# You only install it once on your computer
# After that, it is available in every Python file you write


# ============================================
# STEP 2 — IMPORT NUMPY
# ============================================

# Before using NumPy in any file, you must import it at the TOP of your file

import numpy as np          # import the library and give it a short nickname: np

# "as np" is an ALIAS — a short nickname
# Instead of typing numpy.array() every time, you type np.array()
# "np" is a UNIVERSAL convention — every tutorial, job, and codebase uses np
# NEVER skip the alias — always write: import numpy as np


# ============================================
# PYTHON LIST vs NUMPY ARRAY — THE KEY DIFFERENCE
# ============================================

# Both look similar — but they behave very differently
import numpy as np

python_list  = [10, 20, 30, 40]          # regular Python list
numpy_array  = np.array([10, 20, 30, 40]) # NumPy array created from that list

print(python_list)    # prints: [10, 20, 30, 40]   ← with commas
print(numpy_array)    # prints: [10 20 30 40]       ← WITHOUT commas (NumPy style)

# Notice: NumPy arrays print without commas — that is just how NumPy displays them
# It does NOT mean anything is missing — all 4 values are still there


# ── The TYPE difference ──

print(type(python_list))   # <class 'list'>
print(type(numpy_array))   # <class 'numpy.ndarray'>

# ndarray = N-Dimensional Array
# This is the fundamental building block of all NumPy operations
# We will explore ndarray in detail in arrays.py


# ── The SPEED difference (simple demonstration) ──

# Python list — you must write a loop to add 10 to each element
marks_list   = [45, 78, 92, 60, 55]
result_list  = []
for mark in marks_list:
    result_list.append(mark + 10)          # manually adding 10 one by one
print(result_list)                         # prints: [55, 88, 102, 70, 65]

# NumPy array — NO loop needed — one line does it all
marks_array  = np.array([45, 78, 92, 60, 55])
result_array = marks_array + 10            # adds 10 to ALL elements at once
print(result_array)                        # prints: [55 88 102 70 65]

# Same result — but NumPy does it in ONE line without any loop
# This is called VECTORIZED OPERATION — operates on the whole array at once
# We will cover operations in detail in operations.py


# ============================================
# QUICK SUMMARY — WHAT YOU LEARNED HERE
# ============================================

# NumPy    → Numerical Python — library for fast maths on arrays
# 50x faster than Python lists (uses C internally)
# import numpy as np → always write this at the top of your file
# np is the universal alias — never skip it
# NumPy array → prints without commas, type is numpy.ndarray
# No loops needed → one line operates on ALL elements at once

# NEXT FILE → arrays.py
# You will learn: how arrays are structured, how to create them, and their attributes
