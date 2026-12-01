Python Multiple-Choice Tests | Part 1: Fundamentals

A collection of 50 multiple-choice questions designed to assess and strengthen fundamental Python programming skills.

Topics covered: Input and Output, Operators, Conditional Statements, Loops, Strings, Data Structures, and Functions.

Python version: Python 3.10 or later is required for all questions.

---

Questions

Section 1: Input, Output, and Operators ⭐

Question 1. What is the output of the following code?

print(type(7 / 2))

- A) ""<class 'str'>""
- B) ""<class 'int'>""
- C) ""<class 'float'>""
- D) ""<class 'double'>""

Question 2. What is the output of the following code?

print(7 // 2, 7 % 2, 2 ** 3)

- A) ""4 1 8""
- B) ""3 1 8""
- C) ""3 1 6""
- D) ""3.5 1 6""

Question 3. Which of the following is a valid Python variable name?

- A) ""2name""
- B) ""my-name""
- C) ""_total""
- D) ""class""

Question 4. What is the output of the following code?

print("Py" + "thon" * 2)

- A) ""Pythonthon""
- B) ""Python2""
- C) ""PythonPython""
- D) ""TypeError""

Question 5. What is the output of the following code?

print(int("12") + float("3.5"))

- A) ""TypeError""
- B) ""123.5""
- C) ""15.5""
- D) ""15""

Question 6. What is the output of the following code?

a, b = 5, 3
a, b = b, a
print(a, b)

- A) ""5 5""
- B) ""3 3""
- C) ""3 5""
- D) ""5 3""

Question 7. What data type does the "input()" function return?

- A) Its type depends on the user's input.
- B) "int"
- C) "float"
- D) "str"

Question 8. What is the output of the following code?

name = "Ali"
print(f"{name.upper()}-{len(name)}")

- A) ""ALI-3""
- B) ""Ali-3""
- C) ""ALI-2""
- D) ""ALI - 3""

---

Section 2: Conditional Statements ⭐

Question 9. What is the output of the following code?

x = 15

if x > 10:
    print("A")
elif x > 5:
    print("B")
else:
    print("C")

- A) ""A B""
- B) ""A""
- C) ""B""
- D) ""C""

Question 10. What is the output of the following code?

print(bool(0), bool("0"), bool([]))

- A) ""True True False""
- B) ""False False False""
- C) ""False True False""
- D) ""False True True""

Question 11. What is the output of the following code?

print(True or False and False)

- A) ""False""
- B) ""None""
- C) ""True""
- D) ""SyntaxError""

Question 12. What is the output of the following code?

print(not (3 > 2 and 2 > 5))

- A) ""TypeError""
- B) ""False""
- C) ""None""
- D) ""True""

Question 13. Which of the following is NOT a valid comparison operator in Python 3?

- A) ""==""
- B) ""<>" "
- C) ""!=""
- D) "">=""

Question 14. What is the output of the following code?

x = 5
y = "big" if x > 3 else "small"
print(y)

- A) ""True""
- B) ""small""
- C) ""big""
- D) ""SyntaxError""

Question 15. What is the output of the following code?

print(10 > 5 > 2)

- A) ""None""
- B) ""True""
- C) ""SyntaxError""
- D) ""False""

Question 16. What is the output of the following code?

Note: This code requires Python 3.10 or later.

match 3:
    case 1 | 2:
        print("low")
    case 3 | 4:
        print("mid")
    case _:
        print("high")

- A) ""high""
- B) ""mid""
- C) ""low""
- D) ""SyntaxError""

---

Section 3: Loops ⭐⭐

Question 17. What is the output of the following code?

print(sum(range(1, 6)))

- A) ""10""
- B) ""16""
- C) ""21""
- D) ""15""

Question 18. What is the output of the following code?

for i in range(2, 10, 3):
    print(i, end=" ")

- A) ""2 5 8 11""
- B) ""3 6 9""
- C) ""2 5 8""
- D) ""2 4 6 8""

Question 19. What is the output of the following code?

i = 0

while i < 3:
    i += 1

print(i)

- A) ""2""
- B) ""4""
- C) ""3""
- D) ""0""

Question 20. What is the output of the following code?

for i in range(5):
    if i == 3:
        break
    print(i, end="")

- A) ""012""
- B) ""123""
- C) ""01234""
- D) ""0123""

Question 21. What is the output of the following code?

for i in range(5):
    if i % 2 == 0:
        continue
    print(i, end="")

- A) ""024""
- B) ""13""
- C) ""1234""
- D) ""01234""

Question 22. When does the "else" block of a "for" loop execute?

- A) Always before the loop starts.
- B) Only when an error occurs inside the loop.
- C) When the loop is terminated by "break".
- D) When the loop finishes without executing "break".

Question 23. What is the output of the following code?

c = 0

for i in range(3):
    for j in range(2):
        c += 1

print(c)

- A) ""6""
- B) ""8""
- C) ""5""
- D) ""3""

Question 24. What is the output of the following code?

print(len(range(10, 0, -2)))

- A) ""10""
- B) ""6""
- C) ""5""
- D) ""4""

Question 25. What is the output of the following code?

n = 10
steps = 0

while n > 1:
    n //= 2
    steps += 1

print(steps)

- A) ""3""
- B) ""5""
- C) ""4""
- D) ""2""

Question 26. What is the output of the following code?

s = ""

for i in range(1, 4):
    s += str(i * i) + ","

print(s)

- A) ""1,4,9""
- B) ""1,4,9,""
- C) ""1,8,27,""
- D) ""1,2,3,""

Question 27. What is the time complexity of two nested loops, each executing "n" times?

- A) "O(log n)"
- B) "O(n log n)"
- C) "O(n)"
- D) "O(n²)"

Question 28. What is the output of the following code?

total = 0

for ch in "abc":
    total += ord(ch) - ord("a")

print(total)

- A) ""0""
- B) ""97""
- C) ""6""
- D) ""3""

---

Section 4: Strings ⭐⭐

Question 29. What is the output of the following code?

s = "university"
print(s[2:6])

- A) ""vers""
- B) ""iver""
- C) ""nive""
- D) ""ivers""

Question 30. What is the output of the following code?

print("Hello"[::-1])

- A) ""olleH""
- B) ""Hello""
- C) ""olleh""
- D) ""elloH""

Question 31. What is the output of the following code?

print("a,b,,c".split(","))

- A) ""['a,b,,c']""
- B) ""['a', 'b', 'c']""
- C) ""['a', 'b', '', 'c']""
- D) ""['a', 'b', ' ', 'c']""

Question 32. What happens when the following code is executed?

s = "abc"
s[0] = "x"
print(s)

- A) ""xbc"" is printed.
- B) ""abc"" is printed.
- C) An "IndexError" occurs.
- D) A "TypeError" occurs because strings are immutable.

Question 33. What is the output of the following code?

print("  py  ".strip().upper() + "!")

- A) ""PY!""
- B) ""py!""
- C) ""  PY  !""
- D) ""PY !""

Question 34. What is the output of the following code?

print("banana".count("an"), "banana".find("na"))

- A) ""2 2""
- B) ""3 2""
- C) ""1 2""
- D) ""2 3""

Question 35. What is the output of the following code?

print("-".join(["a", "b", "c"]))

- A) ""-a-b-c""
- B) ""a-b-c""
- C) ""a b c""
- D) ""abc""

Question 36. What is the output of the following code?

print(len("Python 3"), "Python".replace("th", "TH"))

- A) ""8 PYTHON""
- B) ""8 Python""
- C) ""7 PyTHon""
- D) ""8 PyTHon""

---

Section 5: Lists, Tuples, Dictionaries, and Sets ⭐⭐

Question 37. What is the output of the following code?

a = [1, 2, 3]
b = a

b.append(4)

print(a)

- A) ""[1, 2, 3, [4]]""
- B) ""[1, 2, 3, 4]""
- C) ""[4]""
- D) ""[1, 2, 3]""

Question 38. What is the output of the following code?

a = [3, 1, 2]
print(sorted(a), a)

- A) ""[1, 2, 3] [3, 1, 2]""
- B) ""[3, 1, 2] [1, 2, 3]""
- C) ""[1, 2, 3] [1, 2, 3]""
- D) ""None [1, 2, 3]""

Question 39. Which operation raises an error when performed on the following tuple?

t = (1, 2, 3)

- A) "t[0] = 9"
- B) "len(t)"
- C) "t + (4,)"
- D) "t[1:]"

Question 40. What is the output of the following code?

d = {"a": 1, "b": 2}
d["c"] = 3

print(len(d), list(d.keys()))

- A) ""3 ['a', 'b']""
- B) ""2 ['a', 'b']""
- C) ""3 [1, 2, 3]""
- D) ""3 ['a', 'b', 'c']""

Question 41. What is the output of the following code?

print(len({1, 2, 2, 3, 3}))

- A) ""3""
- B) ""5""
- C) ""6""
- D) ""2""

Question 42. What is the output of the following code?

print({"x": 1}.get("y", 0))

- A) ""0""
- B) ""1""
- C) ""None""
- D) ""KeyError""

Question 43. What is the output of the following code?

a = {1, 2, 3}
b = {2, 3, 4}

print(sorted(a ^ b))

- A) ""[2, 3]""
- B) ""[1, 2, 3, 4]""
- C) ""[1, 2, 3]""
- D) ""[1, 4]""

Question 44. What is the output of the following code?

m = [[1, 2], [3, 4]]
print(m[1][0] + m[0][1])

- A) ""5""
- B) ""4""
- C) ""6""
- D) ""7""

Question 45. What is the output of the following code?

l = [1, 2, 3, 4, 5]
print(l[1:4], l[-2:])

- A) ""[2, 3] [4, 5]""
- B) ""[2, 3, 4] [5]""
- C) ""[2, 3, 4] [4, 5]""
- D) ""[1, 2, 3, 4] [5]""

Question 46. What is the time complexity of binary search on a sorted array?

- A) "O(n)"
- B) "O(1)"
- C) "O(log n)"
- D) "O(n log n)"

---

Section 6: Functions ⭐⭐

Question 47. What is the output of the following code?

def f(x, y=2):
    return x * y

print(f(3), f(3, 4))

- A) ""6 12""
- B) ""3 4""
- C) ""6 6""
- D) ""9 12""

Question 48. What is the output of the following code?

def g(*args):
    return len(args)

print(g(1, 2, 3))

- A) ""3""
- B) ""6""
- C) ""(1, 2, 3)""
- D) ""1""

Question 49. What is the output of the following code?

print(
    list(
        map(
            lambda x: x * x,
            filter(lambda x: x % 2 == 0, range(6))
        )
    )
)

- A) ""[4, 16]""
- B) ""[0, 2, 4]""
- C) ""[0, 1, 4, 9, 16, 25]""
- D) ""[0, 4, 16]""

Question 50. What is the output of the following code?

x = 10

def h():
    x = 5

h()
print(x)

- A) ""None""
- B) ""5""
- C) ""UnboundLocalError""
- D) ""10""

---

Answer Key

Question| Correct Answer| Question| Correct Answer
1| C| 26| B
2| B| 27| D
3| C| 28| D
4| A| 29| B
5| C| 30| A
6| C| 31| C
7| D| 32| D
8| A| 33| A
9| B| 34| A
10| C| 35| B
11| C| 36| D
12| D| 37| B
13| B| 38| A
14| C| 39| A
15| B| 40| D
16| B| 41| A
17| D| 42| A
18| C| 43| D
19| C| 44| A
20| A| 45| C
21| B| 46| C
22| D| 47| A
23| A| 48| A
24| C| 49| D
25| A| 50| D

---

🎉 Congratulations & Thank You!

Congratulations on completing all 50 Python questions! 🎉

You've made it to the end of this test, and that's a great achievement. Every question you answered was another step toward improving your Python skills.

Thank you for taking the time to use this collection and practice with it. I hope you learned something new along the way!

⭐ If you found this test helpful:

- Give this repository a Star ⭐ on GitHub to support the project.
- Follow my GitHub profile to stay updated on new tests and Python projects.
- Share this repository with other Python learners who might find it useful.

Keep learning, keep practicing, and never stop improving!

Happy Coding! 💻

— Created by Ghazal
