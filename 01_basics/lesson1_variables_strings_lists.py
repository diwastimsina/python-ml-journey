# ============================================================
# LESSON 1: Variables, Strings, and Lists
# ============================================================
# Run each section one at a time. Read the comments carefully.
# Then try the exercises at the bottom!
# ============================================================


# ------------------------------------------------------------
# PART 1: VARIABLES & DATA TYPES
# ------------------------------------------------------------
# A variable is a named box that holds a value.
# Python automatically figures out the type — no need to declare it.

name = "Diwas"          # str  (text)
age = 22                # int  (whole number)
height = 5.9            # float (decimal number)
is_student = True       # bool (True or False)

# type() tells you what type a variable is
print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(type(height))     # <class 'float'>
print(type(is_student)) # <class 'bool'>


# ------------------------------------------------------------
# PART 2: STRINGS
# ------------------------------------------------------------
# Strings are text. Always wrapped in quotes (single or double).

greeting = "Hello, " + name    # concatenation (joining strings)
print(greeting)                 # Hello, Diwas

# f-strings: the cleanest way to embed variables in text
print(f"My name is {name} and I am {age} years old.")
print(f"In 5 years I will be {age + 5}.")  # you can do math inside {}

# Useful string methods
sentence = "  python is awesome  "
print(sentence.strip())         # remove leading/trailing spaces
print(sentence.strip().upper()) # PYTHON IS AWESOME
print(sentence.strip().title()) # Python Is Awesome
print(sentence.strip().replace("awesome", "powerful"))

# String indexing — access individual characters
word = "Python"
print(word[0])   # P  (first character, index starts at 0)
print(word[-1])  # n  (last character)
print(word[0:3]) # Pyt (slice: from index 0 up to but not including 3)
print(len(word)) # 6  (length of string)


# ------------------------------------------------------------
# PART 3: LISTS
# ------------------------------------------------------------
# A list holds multiple values in order. Use square brackets [].

fruits = ["apple", "banana", "cherry", "mango"]

print(fruits[0])     # apple  (first item)
print(fruits[-1])    # mango  (last item)
print(fruits[1:3])   # ['banana', 'cherry']  (slice)
print(len(fruits))   # 4

# Modifying a list
fruits.append("grape")      # add to end
fruits.insert(1, "blueberry") # insert at position 1
fruits.remove("banana")     # remove by value
print(fruits)

# Looping through a list
print("\n--- All fruits ---")
for fruit in fruits:
    print(fruit)

# List of numbers
scores = [85, 92, 78, 95, 88]
print(f"\nHighest score: {max(scores)}")
print(f"Lowest score:  {min(scores)}")
print(f"Average score: {sum(scores) / len(scores):.1f}")

# Check if something is in a list
print("apple" in fruits)    # True
print("durian" in fruits)   # False


# ============================================================
# EXERCISES — Try these yourself!
# ============================================================
# 1. Create a variable for your favorite programming language
#    and print: "I am learning [language]!"

# 2. Create a list of 5 countries you want to visit.
#    Print only the first 3 using slicing.

# 3. Add a new country to your list, then print the total count.

# 4. Create a list of numbers [4, 7, 2, 9, 1, 5].
#    Print the max, min, and average.
language = "Python"
print(f"I am learning {language}!")

countries = ["USA", "Canada", "Mexico", "Brazil", "Argentina"]

print(countries[0:3])
countries.append("Chile")
print(f" Total countries: {len(countries)}")

numbers=[4, 7, 2, 9, 1, 5]
print(f"\nHighest number: {max(numbers)}")
print(f"Lowest number: {min(numbers)}")
print(f"Average number: {sum(numbers) / len(numbers):.1f}")