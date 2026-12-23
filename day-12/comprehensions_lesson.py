"""
DAY 12 LESSON — List & Dictionary Comprehensions (Easy -> Advanced -> Industrial)
Run: python day-12/comprehensions_lesson.py

ANALOGY: A comprehension is an assembly line in 1 line:
         [transform(x)  for x in items  if condition]
WHEN TO USE:     Transforming or filtering a list, set, or dict cleanly in 1 line.
WHEN NOT TO USE: Don't cram 3 nested loops or complex logic into 1 line (use a normal loop!).
JS BRIDGE:       Python `[x*2 for x in arr if x > 0]` == JS `arr.filter(x => x > 0).map(x => x * 2)`
"""


# =========================================================
# LEVEL 1: EASY MODE (The Intuition — 30 Seconds)
# =========================================================
print("=== LEVEL 1: EASY MODE ===")
nums = [1, 2, 3, 4, 5]

# 1. List comprehension (transform)
doubled = [n * 2 for n in nums]
print("1. Doubled:", doubled)

# 2. List comprehension + filter (`if` at the end)
evens = [n for n in nums if n % 2 == 0]
print("2. Evens only:", evens)

# 3. Set comprehension (unique values automatically!)
raw_tags = [" AI", "python", "ai ", "SQL"]
clean_set = {t.strip().lower() for t in raw_tags}
print("3. Set comp:", clean_set)

# 4. Dict comprehension (`{key: value for ...}`)
squares = {n: n ** 2 for n in range(1, 5)}
print("4. Dict comp:", squares)

# PREDICT BEFORE RUNNING: What does `[n if n > 0 else 0 for n in [-2, 3, -1]]` output?
clamped = [n if n > 0 else 0 for n in [-2, 3, -1]]
print("5. Inline if/else (ternary):", clamped)


# =========================================================
# LEVEL 2: ADVANCED MODE (Under the Hood, Performance & Traps)
# =========================================================
print("\n=== LEVEL 2: ADVANCED MODE ===")
# GLOSSARY:
#   comprehension = builds the whole list/dict in memory immediately
#   generator     = `(x for x in ...)` computes 1 item at a time (lazy, O(1) RAM)

# 1. Junior vs Senior: Loop vs Comprehension
# Junior:
#   clean = []
#   for s in ["  A ", "", " B"]:
#       if s.strip():
#           clean.append(s.strip().lower())
# Senior:
clean = [s.strip().lower() for s in ["  A ", "", " B"] if s.strip()]
print("Senior clean:", clean)

# 2. Nested flattening (outer loop first, inner loop second):
matrix = [[1, 2], [3, 4], [5]]
flat = [num for row in matrix for num in row]
print("Flattened matrix:", flat)

# 3. Trap: `if` BEFORE `for` = transform (needs `else`!)
#          `if` AFTER `for`  = filter (no `else`!)
# TRY BREAKING IT (SyntaxError if you put `if x > 0 else 0` AFTER `for`):
# bad = [x for x in [1, -1] if x > 0 else 0]


# =========================================================
# LEVEL 3: INDUSTRIAL MODE (Real Backend & AI Production)
# =========================================================
print("\n=== LEVEL 3: INDUSTRIAL MODE ===")
# [USED IN: FastAPI Response Filtering & AI RAG Metadata Indexing]

docs = [
    {"id": "d1", "score": 0.92, "text": "  FastAPI guide  "},
    {"id": "d2", "score": 0.41, "text": "  Old notes  "},
    {"id": "d3", "score": 0.88, "text": "  RAG pipeline  "},
]

# Filter high-confidence RAG chunks (>= 0.8) and map id -> cleaned text:
relevant_map = {
    doc["id"]: doc["text"].strip()
    for doc in docs
    if doc["score"] >= 0.8
}
print("RAG Relevant Chunks:", relevant_map)

# FEYNMAN CHECK (answer in 1 sentence):
# -> When is a normal `for` loop better than a comprehension?
