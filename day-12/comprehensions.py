"""
[THE SYSTEM] QUEST — Day 12: List & Dictionary Comprehensions
Started: 19:35 (2026-11-22)

Run lesson first:
    python day-12/comprehensions_lesson.py

Then complete each function below and run:
    python day-12/comprehensions.py
"""


# ---------------------------------------------------------
# WARM-UP ENCOUNTER (+40 XP) — Dict .get() Review
# ---------------------------------------------------------
def count_words(words: list[str]) -> dict[str, int]:
    """
    GOAL: Count how many times each lowercase word appears (skip empty strings).
    EXAMPLE:
      count_words(["AI", "ai", "  ", "Python"]) -> {"ai": 2, "python": 1}

    CONCEPT INVOLVED:
      - String cleaning: `.strip().lower()` + `if clean:`
      - Safe dict counting: `counts[clean] = counts.get(clean, 0) + 1`
    """
    # TODO 1: Create an empty dict `counts = {}`
    # TODO 2: Loop over `words`, clean each word, skip empty, and increment with `.get(clean, 0) + 1`
    # TODO 3: Return `counts`
    counts = {}

    for w in words:
      clean = w.strip().lower()
      if clean: 
        counts[clean] = counts.get(clean, 0) + 1
    return counts



# ---------------------------------------------------------
# QUEST 1 — List Comprehension (Filter + Transform)
# ---------------------------------------------------------
def clean_usernames(names: list[str]) -> list[str]:
    """
    GOAL: Strip spaces, lowercase each name, and skip empty strings — using ONE list comprehension.
    EXAMPLE:
      clean_usernames(["  Zack ", "  ", "MIKA"]) -> ["zack", "mika"]

    CONCEPT INVOLVED:
      - List comprehension with filter: `[expr for item in items if condition]`
    """
    # TODO: Return a single list comprehension
    clean = [s.strip().lower() for s in names if s.strip()]
    return clean


# ---------------------------------------------------------
# QUEST 2 — Dictionary Comprehension (Swap / Filter)
# ---------------------------------------------------------
def passing_grades(scores: dict[str, int], passing: int = 60) -> dict[str, int]:
    """
    GOAL: Return a new dictionary containing ONLY students with score >= `passing`.
    EXAMPLE:
      passing_grades({"Ali": 55, "Mika": 82, "Zack": 90}) -> {"Mika": 82, "Zack": 90}

    CONCEPT INVOLVED:
      - Dict comprehension: `{k: v for k, v in scores.items() if ...}`
    """
    # TODO: Return a single dict comprehension
    return {k: v for k, v in scores.items() if v >= passing}


# ---------------------------------------------------------
# QUEST 3 (INDUSTRIAL) — RAG Chunk Filter
# ---------------------------------------------------------
def high_score_ids(chunks: list[dict], min_score: float = 0.75) -> list[str]:
    """
    GOAL: Given a list of RAG chunk dicts `{"id": "...", "score": 0.85}`,
          return a list of `id`s whose `score >= min_score`.
    EXAMPLE:
      high_score_ids([{"id": "c1", "score": 0.9}, {"id": "c2", "score": 0.5}]) -> ["c1"]

    CONCEPT INVOLVED:
      - Extracting a dict field inside a list comprehension: `[c["id"] for c in chunks if ...]`
    """
    # TODO: Return a single list comprehension
    return [c["id"] for c in chunks if c["score"] >= min_score]


# ---------------------------------------------------------
# SELF-TESTS (Do not edit below — run the file to check!)
# ---------------------------------------------------------
if __name__ == "__main__":
    # Warm-up tests
    assert count_words(["AI", "ai", "  ", "Python"]) == {"ai": 2, "python": 1}
    assert count_words([]) == {}

    # Quest 1 tests
    assert clean_usernames(["  Zack ", "  ", "MIKA"]) == ["zack", "mika"]
    assert clean_usernames(["   "]) == []

    # Quest 2 tests
    assert passing_grades({"Ali": 55, "Mika": 82, "Zack": 90}) == {"Mika": 82, "Zack": 90}
    assert passing_grades({"Ali": 40}, passing=50) == {}

    # Quest 3 tests
    sample = [{"id": "c1", "score": 0.9}, {"id": "c2", "score": 0.5}, {"id": "c3", "score": 0.75}]
    assert high_score_ids(sample) == ["c1", "c3"]

    print("ALL DAY 12 QUESTS CLEARED!")
