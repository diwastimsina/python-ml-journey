# ============================================================
# LESSON 2: Conditionals and Loops
# ============================================================


# ------------------------------------------------------------
# PART 1: IF / ELIF / ELSE
# ------------------------------------------------------------
# Make decisions in code based on conditions.

age = 20

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

# Multiple conditions with elif
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Score: {score} → Grade: {grade}")

# Combining conditions with and / or / not
temperature = 25
is_raining = False

if temperature > 20 and not is_raining:
    print("Good day for a walk!")

if temperature < 0 or is_raining:
    print("Stay inside.")


# ------------------------------------------------------------
# PART 2: FOR LOOPS
# ------------------------------------------------------------
# Repeat an action for each item in a sequence.

# Loop over a list
languages = ["Python", "Java", "C++", "Go"]
for lang in languages:
    print(f"Language: {lang}")

# Loop with range()
# range(5)     → 0, 1, 2, 3, 4
# range(1, 6)  → 1, 2, 3, 4, 5
# range(0, 10, 2) → 0, 2, 4, 6, 8  (step of 2)
print("\n--- Counting ---")
for i in range(1, 6):
    print(f"Count: {i}")

# Loop with index using enumerate()
print("\n--- With index ---")
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Loop and build a new list
numbers = [1, 2, 3, 4, 5]
squares = []
for n in numbers:
    squares.append(n ** 2)
print(f"\nSquares: {squares}")

# Shortcut: list comprehension (same thing in one line)
squares2 = [n ** 2 for n in numbers]
print(f"Squares (comprehension): {squares2}")


# ------------------------------------------------------------
# PART 3: WHILE LOOPS
# ------------------------------------------------------------
# Repeat as long as a condition is True.

count = 0
while count < 5:
    print(f"count = {count}")
    count += 1   # same as: count = count + 1

# break: exit the loop early
print("\n--- break example ---")
for i in range(10):
    if i == 5:
        break       # stop when i hits 5
    print(i)

# continue: skip current iteration
print("\n--- continue example (skip evens) ---")
for i in range(10):
    if i % 2 == 0:
        continue    # skip even numbers
    print(i)


# ============================================================
# EXERCISES
# ============================================================
# 1. Write an if/elif/else that takes a variable `bmi` (set it to 27.5)
#    and prints:
#    - "Underweight"  if bmi < 18.5
#    - "Normal"       if 18.5 <= bmi < 25
#    - "Overweight"   if 25 <= bmi < 30
#    - "Obese"        if bmi >= 30

# 2. Use a for loop to print the multiplication table of 7 (7x1 to 7x10).
#    Format: "7 x 1 = 7"

# 3. Use a for loop and a list to collect only even numbers from [1..20].
#    Print the result list.
#    Hint: use range(1, 21) and check if n % 2 == 0

# 4. Use a while loop to find the first number greater than 1 that is
#    divisible by both 3 and 7. Print it.
