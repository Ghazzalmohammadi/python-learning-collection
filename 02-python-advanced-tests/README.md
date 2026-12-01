Python Multiple-Choice Tests | Part 2: Advanced

About This Collection

A collection of 50 multiple-choice questions designed for students who have completed the fundamentals of Python.

The topics include recursion, file handling, exception handling, object-oriented programming, algorithms, advanced Python features, and commonly used libraries.

This repository is Part 2 of a two-part question series.

Designed by: Ghazal

This question collection was carefully created by Ghazal to support students in learning and improving their programming skills. Its style and difficulty level were inspired by programming exercises and exams from Shahid Beheshti University in Tehran.

This is an independent educational resource and is not officially affiliated with the university. Suggestions and corrections are always welcome.

What You Will Learn

After completing this collection, you should be able to:

- Trace recursive functions and correctly define base cases.
- Work with files, JSON, and exceptions in a clean and reliable way.
- Explain object-oriented programming concepts such as inheritance, polymorphism, encapsulation, and Method Resolution Order (MRO).
- Understand the time complexity of classic sorting, searching, and graph algorithms.
- Use decorators, generators, and context managers correctly.

Prerequisites

Completion of Part 1, or a solid understanding of Python fundamentals, including conditions, loops, functions, lists, and dictionaries.

Table of Contents

Chapter| Number of Questions
Chapter 7: Recursion ⭐⭐| 6
Chapter 8: File Handling ⭐⭐| 6
Chapter 9: Exception Handling ⭐⭐| 4
Chapter 10: Object-Oriented Programming ⭐⭐⭐| 14
Chapter 11: Algorithms ⭐⭐⭐| 10
Chapter 12: Advanced Python ⭐⭐⭐⭐| 5
Chapter 13: Libraries and Tools ⭐⭐⭐| 5
Total| 50

How to Use This Collection

1. Each question has four options, and only one option is correct.
2. Try to answer the questions without running the code or looking for help.
3. Compare your answers with the answer key at the end of this file.
4. For code-output questions, run the code and make sure you understand why the answer is correct.
5. Review the chapters where you made the most mistakes.

Score Evaluation

Correct Answers (out of 50)| Evaluation
45–50| Excellent! You are ready for the next step.
35–44| Very Good! Review a few topics.
25–34| Acceptable. Review the chapters you found difficult.
Below 25| Strengthen your fundamentals with more practice.

Difficulty Levels:

⭐ Easy | ⭐⭐ Intermediate | ⭐⭐⭐ Challenging | ⭐⭐⭐⭐ Advanced

---

Questions

Chapter 7: Recursion ⭐⭐

51. What is the output of the following code?

def f(n):
    return 1 if n <= 1 else n * f(n - 1)

print(f(5))

- A) "25"
- B) "24"
- C) "720"
- D) "120"

52. What is the role of a base case in a recursive function?

- A) Increasing execution speed by eliminating memory usage
- B) Converting the function into a "for" loop
- C) Stopping the recursion and preventing infinite function calls
- D) Determining the data type of the return value

53. What is the output of the following code?

def s(n):
    return 0 if n == 0 else n % 10 + s(n // 10)

print(s(2345))

- A) "23"
- B) "14"
- C) "5"
- D) "10"

54. What is the output of the following code?

def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(7))

- A) "8"
- B) "21"
- C) "34"
- D) "13"

55. What is the approximate default recursion limit in Python, returned by "sys.getrecursionlimit()"?

- A) "10000"
- B) Unlimited
- C) "1000"
- D) "100"

Note: The recursion limit is configurable and may vary depending on the Python implementation and environment.

56. What is the minimum number of moves required to solve the Tower of Hanoi puzzle with 4 disks?

- A) "8"
- B) "12"
- C) "16"
- D) "15"

Chapter 8: File Handling ⭐⭐

57. What happens when an existing file is opened using "open("a.txt", "w")"?

- A) The existing file content is erased.
- B) New content is added to the end of the file.
- C) A "FileExistsError" occurs.
- D) The file is opened in read-only mode.

58. Which file mode is suitable for appending text to the end of an existing file?

- A) ""w""
- B) ""a""
- C) ""x""
- D) ""r""

59. What is the main advantage of using "with open(...) as f:"?

- A) Encrypting the file content
- B) Automatically closing the file, even if an exception occurs
- C) Increasing file-reading speed
- D) Preventing all types of errors

60. What does the "readlines()" method return?

- A) A list of strings, where each string represents one line of the file
- B) The total number of lines in the file
- C) A single string containing the entire file
- D) Only the first line of the file

61. What is the output of the following code?

import json

print(json.dumps({"a": [1, 2]}))

- A) "{'a': [1, 2]}"
- B) "{"a":[1,2]}"
- C) "{"a": [1, 2]}"
- D) "{"a": (1, 2)}"

62. Which Python standard library module is used to read and write CSV files?

- A) "csv"
- B) "pickle"
- C) "zipfile"
- D) "re"

Chapter 9: Exception Handling ⭐⭐

63. What is the output of the following code?

try:
    print(int("x"))
except ValueError:
    print("V")
except Exception:
    print("E")

- A) "E"
- B) "ValueError"
- C) "V"
- D) "x"

64. What is the output of the following code?

try:
    x = 1 / 0
except ZeroDivisionError:
    print("Z", end=" ")
else:
    print("E", end=" ")
finally:
    print("F")

- A) "E F"
- B) "Z E F"
- C) "F"
- D) "Z F"

65. Which class should a custom exception inherit from?

- A) "BaseError"
- B) "Exception"
- C) "object"
- D) "Error"

66. Which exception is raised when the following code is executed?

l = [1, 2]
print(l[5])

- A) "IndexError"
- B) "TypeError"
- C) "ValueError"
- D) "KeyError"

Chapter 10: Object-Oriented Programming ⭐⭐⭐

67. What is the role of the "__init__" method in a class?

- A) Deleting an object from memory
- B) Initializing an object's attributes when it is created
- C) Inheriting from a parent class
- D) Defining a static method

68. What is the output of the following code?

class A:
    x = 0

a = A()
b = A()
A.x = 5

print(a.x, b.x)

- A) "5 0"
- B) "0 5"
- C) "5 5"
- D) "0 0"

69. What is the output of the following code?

class P:
    def __init__(self, n):
        self.n = n

    def __str__(self):
        return f"P({self.n})"

print(P(2))

- A) "2"
- B) "P"
- C) "<__main__.P object>"
- D) "P(2)"

70. What is the output of the following code?

class A:
    def f(self):
        return "A"

class B(A):
    def f(self):
        return super().f() + "B"

print(B().f())

- A) "AB"
- B) "A"
- C) "B"
- D) "BA"

71. What is the output of the following code?

class A:
    def __init__(self):
        self.__x = 1

a = A()
print(hasattr(a, "__x"))

- A) "AttributeError"
- B) "False"
- C) "1"
- D) "True"

72. What does the "@property" decorator do?

- A) Converts a method into a class method
- B) Prevents inheritance
- C) Creates a global variable
- D) Allows a method to be accessed like an attribute, without parentheses

73. What does polymorphism mean?

- A) Creating a new class from another class
- B) Different implementations of a method with the same name in different classes
- C) Defining a variable at the class level
- D) Hiding a class's internal data

74. What is the main characteristic of "@staticmethod"?

- A) It does not receive "self" or "cls" automatically.
- B) It must always return a value.
- C) It can only be called on instances.
- D) It cannot accept any arguments.

75. What is the output of the following code?

class V:
    def __init__(self, x):
        self.x = x

    def __add__(self, o):
        return V(self.x + o.x)

print((V(1) + V(2)).x)

- A) "3"
- B) "TypeError"
- C) "V(3)"
- D) "12"

76. What is the output of the following code?

class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

print([c.__name__ for c in D.__mro__])

- A) "['D', 'B', 'A', 'C', 'object']"
- B) "['D', 'B', 'C', 'A', 'object']"
- C) "['D', 'C', 'B', 'A', 'object']"
- D) "['D', 'A', 'B', 'C', 'object']"

77. What happens when "S()" is executed in the following code?

from abc import ABC, abstractmethod

class S(ABC):
    @abstractmethod
    def f(self):
        pass

S()

- A) An "AttributeError" is raised.
- B) A "TypeError" is raised.
- C) A "NotImplementedError" is raised.
- D) An object is created without any error.

78. What is the output of the following code?

s = []
s.append(1)
s.append(2)
s.append(3)
s.pop()

print(s)

- A) "[1, 2, 3]"
- B) "[1, 2]"
- C) "[3]"
- D) "[2, 3]"

79. What is the output of the following code?

from collections import deque

q = deque([1, 2, 3])
q.popleft()

print(q)

- A) "deque([3])"
- B) "deque([2, 3])"
- C) "deque([1, 2])"
- D) "[2, 3]"

80. What order does an inorder traversal of a Binary Search Tree (BST) produce?

- A) Ascending (sorted) order
- B) Descending order
- C) Insertion order
- D) The root is always visited last

Chapter 11: Algorithms ⭐⭐⭐

81. What is the time complexity of binary search?

- A) "O(log n)"
- B) "O(n log n)"
- C) "O(n)"
- D) "O(n²)"

82. What is the worst-case time complexity of Quick Sort?

- A) "O(log n)"
- B) "O(n)"
- C) "O(n log n)"
- D) "O(n²)"

83. What is the time complexity of Merge Sort?

- A) "O(n)"
- B) "O(n²)"
- C) "O(n log n)"
- D) "O(log n)"

84. Which data structure is used in a standard BFS implementation?

- A) Binary tree
- B) Hash table
- C) Queue
- D) Stack

85. Which data structure is commonly used in an iterative DFS implementation?

- A) Stack
- B) Queue
- C) Priority queue
- D) Sorted array

86. What is a requirement for Dijkstra's algorithm to work correctly?

- A) The graph must be unweighted.
- B) The graph must be a tree.
- C) The graph must contain cycles.
- D) All edge weights must be non-negative.

87. What types of problems are suitable for Dynamic Programming (DP)?

- A) Problems with overlapping subproblems and optimal substructure
- B) Problems that can only be solved using a greedy approach
- C) Problems with completely independent subproblems and no repetition
- D) Only problems that do not contain nested loops

88. What is the output after one complete left-to-right pass of Bubble Sort using the following code?

a = [5, 1, 4, 2, 8]

for i in range(len(a) - 1):
    if a[i] > a[i + 1]:
        a[i], a[i + 1] = a[i + 1], a[i]

print(a)

- A) "[1, 2, 4, 5, 8]"
- B) "[1, 4, 2, 5, 8]"
- C) "[1, 4, 2, 8, 5]"
- D) "[5, 1, 4, 2, 8]"

89. What is the length of the Longest Common Subsequence (LCS) of the strings ""ABCBDAB"" and ""BDCABA""?

- A) "4"
- B) "6"
- C) "3"
- D) "5"

90. What is the average time complexity of solving the Two-Sum problem using a hash table (dictionary)?

- A) "O(log n)"
- B) "O(n)"
- C) "O(n log n)"
- D) "O(n²)"

Chapter 12: Advanced Python ⭐⭐⭐⭐

91. What is the output of the following code?

def d(f):
    def w():
        print("A", end=" ")
        f()
    return w

@d
def g():
    print("B")

g()

- A) "A"
- B) "A B"
- C) "B A"
- D) "B"

92. What is the output of the following code?

g = (i for i in range(3))
print(next(g), next(g))

- A) "0 1"
- B) "0 1 2"
- C) "0 0"
- D) "1 2"

93. What is the main difference between "yield" and "return" in a function?

- A) "yield" permanently terminates the function.
- B) "yield" only prints a value and does not return anything.
- C) "yield" pauses the function and preserves its state so execution can resume later.
- D) "yield" only works inside classes.

94. Which two methods must be defined to create a context manager using a class?

- A) "__start__" and "__end__"
- B) "__init__" and "__del__"
- C) "__open__" and "__close__"
- D) "__enter__" and "__exit__"

95. What is the output of the following code?

print([x * x for x in range(5) if x % 2])

- A) "[0, 4, 16]"
- B) "[1, 4, 9]"
- C) "[0, 1, 4, 9, 16]"
- D) "[1, 9]"

Chapter 13: Libraries and Tools ⭐⭐⭐

96. By default, how many rows does the "head()" method in pandas return?

- A) "1"
- B) "5"
- C) "10"
- D) "3"

97. Which function is used to create a line plot in Matplotlib?

- A) "plt.line()"
- B) "plt.graph()"
- C) "plt.curve()"
- D) "plt.plot()"

98. What is the main purpose of using a virtual environment ("venv")?

- A) Increasing Python execution speed
- B) Encrypting project code
- C) Isolating each project's dependencies from those of other projects
- D) Converting code into an executable ".exe" file

99. By default, which test functions does pytest discover and run?

- A) Functions whose names start with "run_"
- B) Functions whose names start with "test_"
- C) Only functions inside a class named "Main"
- D) Functions whose names start with "assert_"

100. What is the output of the following code?

import json

print(type(json.loads("[1, 2]")).__name__)

- A) "list"
- B) "tuple"
- C) "dict"
- D) "str"

---

Answer Key

Question| Answer| Question| Answer| Question| Answer| Question| Answer| Question| Answer
51| D| 52| C| 53| B| 54| D| 55| C
56| D| 57| A| 58| B| 59| B| 60| A
61| C| 62| A| 63| C| 64| D| 65| B
66| A| 67| B| 68| C| 69| D| 70| A
71| B| 72| D| 73| B| 74| A| 75| A
76| B| 77| B| 78| B| 79| B| 80| A
81| A| 82| D| 83| C| 84| C| 85| A
86| D| 87| A| 88| B| 89| A| 90| B
91| B| 92| A| 93| C| 94| D| 95| D
96| B| 97| D| 98| C| 99| B| 100| A

---

Congratulations! You Made It!

Reaching the end of this collection shows your commitment to learning. Programming skills grow through consistent practice, so keep learning, keep coding, and keep improving.

Best of luck on your programming journey!

If You Found This Collection Helpful

- ⭐ Give this repository a Star to help more students discover it.
- Follow my GitHub profile to stay updated on future collections.
- Share it with your friends and classmates.
- Found an issue or have a suggestion? Feel free to open an Issue or submit a Pull Request.

---

Designed and Written by: Ghazal
