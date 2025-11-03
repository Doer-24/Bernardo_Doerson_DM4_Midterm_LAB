# Description: Tuples and Sets Laboratory

import math
from collections import Counter

# --- Task 2.1: Coordinate System with Tuples ---

def distance(p1, p2):
    return math.sqrt((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2)

def midpoint(p1, p2):
    return ((p1[0]+p2[0])/2, (p1[1]+p2[1])/2)

# Points as tuples
A = (2, 3)
B = (8, 7)
C = (5, 1)

points = (A, B, C)
print("Points:", points)

print("Distance A-B:", distance(A, B))
print("Midpoint A-B:", midpoint(A, B))

# Demonstrate immutability
try:
    A[0] = 10
except TypeError:
    print("Error: Tuples are immutable!")

# --- Task 2.2: Unique Word Counter with Sets ---
print("\n--- Unique Word Counter ---")

text = "Python is a programming language. Python is easy to learn. Python is powerful."
words = text.lower().replace('.', '').split()
unique_words = set(words)

print("Total words:", len(words))
print("Unique words:", len(unique_words))
print("Unique set:", unique_words)

# Most common words
counter = Counter(words)
print("\nWord Frequencies:")
for word, freq in counter.most_common():
    print(f"{word}: {freq}")

#D☼