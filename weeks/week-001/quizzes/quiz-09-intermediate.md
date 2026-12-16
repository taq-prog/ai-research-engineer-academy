# Python Week 001 — Quiz 9 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** Single-select, multi-select, true/false

This set adds new practical topics without repeating the previous quiz: dictionary views, caching, itertools grouping, heaps, binary search, slots, structural pattern matching, assignment expressions, pytest output/log capture, and subprocess error handling. Every question includes option-by-option explanations and a hint.

---

## Question 1 — Dictionary views (Single-select)

What does this code print?

```python
data = {"a": 1, "b": 2}
keys = data.keys()
data["c"] = 3
print(list(keys))
```

A. `['a', 'b']`  
B. `['a', 'b', 'c']`  
C. An empty list  
D. It raises `RuntimeError`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** A keys view is not a snapshot created at the time `keys()` is called.
- **B — Correct.** Dictionary views are dynamic, so the later insertion is visible when the view is iterated.
- **C — Incorrect.** The view reflects the dictionary's current keys; it is not initially empty.
- **D — Incorrect.** The dictionary is modified before iteration begins, so this code does not trigger the iterator-mutation error associated with changing a dictionary during iteration.

**Hint:** Distinguish a live view from a copied list.

---

## Question 2 — Memoization with functools (Single-select)

A recursive function repeatedly computes the same results for the same arguments. Which standard-library decorator can cache calls using their arguments as cache keys?

A. `functools.lru_cache`  
B. `itertools.groupby`  
C. `operator.itemgetter`  
D. `contextlib.suppress`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** `lru_cache` memoizes function results; repeated calls with the same hashable arguments can reuse cached results.
- **B — Incorrect.** `groupby` groups adjacent equal keys in an iterable; it does not cache function calls.
- **C — Incorrect.** `itemgetter` builds a callable for retrieving items or attributes.
- **D — Incorrect.** `suppress` is a context manager for ignoring specified exception types.

**Hint:** Look for a decorator in the standard library whose name describes a least-recently-used cache.

---

## Question 3 — itertools.groupby (True/false)

For an arbitrary iterable, `itertools.groupby()` automatically combines all items with the same key into one group, even when equal-key items are separated by other keys.

A. True  
B. False

**Correct answer: B — False**

**Option explanations:**
- **A — Incorrect.** This describes global grouping, but `groupby` creates a new group when the key changes as it walks through the input.
- **B — Correct.** Only consecutive items with equal keys are grouped together; sorting by the same key first is a common way to collect equal keys into contiguous runs.

**Hint:** Think about whether the function needs to remember earlier groups after it has moved on.

---

## Question 4 — Heap operations (Single-select)

You have a very large iterable and need only its five largest values. Which standard-library approach is designed for this task?

A. `heapq.nlargest(5, values)`  
B. `sorted(values)[:5]`  
C. `heapq.nsmallest(5, values)`  
D. `list(values)[:5]`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** `nlargest` returns the largest requested number of elements without requiring the caller to sort the entire iterable explicitly.
- **B — Incorrect.** Sorting ascending and taking the first five returns the five smallest values, not the largest.
- **C — Incorrect.** `nsmallest` selects the smallest values.
- **D — Incorrect.** Slicing the first five elements selects by input position, not by numeric magnitude.

**Hint:** Check both the direction (largest versus smallest) and whether selection is based on value or position.

---

## Question 5 — Binary search with bisect (Single-select)

Given a list sorted in ascending order, what does `bisect_left(values, target)` return?

A. The index of the first element equal to `target`, or the insertion point before equal elements  
B. The index of the last element equal to `target`, or the insertion point after equal elements  
C. The number of elements smaller than `target`, minus one  
D. A new sorted list with `target` inserted

**Correct answer: A**

**Option explanations:**
- **A — Correct.** `bisect_left` returns the leftmost insertion position that keeps the list sorted; if equal values exist, that position is before them.
- **B — Incorrect.** The rightmost insertion position is provided by `bisect_right` (also exposed as `bisect`).
- **C — Incorrect.** The insertion position is the count of elements smaller than the target, not that count minus one.
- **D — Incorrect.** The bisect functions return an index and do not modify the list.

**Hint:** Imagine inserting the target while preserving ascending order, then decide which side of existing equal values is used.

---

## Question 6 — __slots__ (Multi-select)

A class declares `__slots__ = ("x", "y")`. Which statements are generally correct for a normal class that does not also inherit an instance dictionary from a base class? Select all that apply.

A. Instances normally do not get an automatic `__dict__` for arbitrary attributes.  
B. Assigning an undeclared attribute such as `obj.z = 3` normally raises `AttributeError`.  
C. Every attribute declared in `__slots__` becomes a class-level property shared by all instances.  
D. `__slots__` can reduce per-instance memory overhead in suitable classes.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** With no inherited instance dictionary and no `__dict__` slot, instances do not have the usual dictionary for arbitrary attributes.
- **B — Correct.** Only the declared slot names (and any other explicitly supported slots) can be assigned as instance attributes.
- **C — Incorrect.** Slot descriptors are defined on the class, but the stored values belong to each individual instance.
- **D — Correct.** Avoiding a per-instance dictionary can reduce memory use, especially when creating many instances.

**Hint:** Consider how slots affect where instance attributes are stored and which names are permitted.

---

## Question 7 — Structural pattern matching (Single-select)

In Python 3.10+, what does this pattern do?

```python
match point:
    case (x, y):
        print(x, y)
```

A. Matches any two-element sequence, including a two-element list or tuple  
B. Matches only a tuple of exactly two integers  
C. Matches any iterable, regardless of its length  
D. Assigns the first two elements without checking the structure

**Correct answer: A**

**Option explanations:**
- **A — Correct.** A sequence pattern can match supported sequence objects with the required length, including lists and tuples; it binds the two matched elements to `x` and `y`.
- **B — Incorrect.** The pattern does not require a tuple specifically, and it does not impose integer types.
- **C — Incorrect.** The sequence must satisfy the pattern's length and sequence-matching rules; arbitrary iterables are not all accepted.
- **D — Incorrect.** Pattern matching checks whether the subject matches before binding names in the successful case.

**Hint:** Separate the structural requirement from assumptions about the concrete container type and element types.

---

## Question 8 — Assignment expressions (Single-select)

What is the value of `result` after this code runs?

```values = [2, 4, 6]
if (count := len(values)) > 2:
    result = count
```

A. `0`  
B. `2`  
C. `3`  
D. `None`

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** The list contains three elements, so its length is not zero.
- **B — Incorrect.** The list has three elements; the expression does not count only even values.
- **C — Correct.** The walrus operator assigns `len(values)` (which is 3) to `count`; the condition is true and assigns that value to `result`.
- **D — Incorrect.** The assignment expression produces the assigned value, and the true branch sets `result` to it.

**Hint:** Evaluate the assignment expression first, then evaluate the comparison.

---

## Question 9 — pytest output and logging capture (Multi-select)

A test needs to verify text written to standard output and a message emitted through Python's logging system. Which pytest fixtures are intended for these tasks? Select all that apply.

A. `capsys`  
B. `caplog`  
C. `tmp_path`  
D. `monkeypatch`

**Correct answers: A, B**

**Option explanations:**
- **A — Correct.** `capsys` captures writes to standard output and standard error.
- **B — Correct.** `caplog` captures log records, allowing a test to inspect logged messages and levels.
- **C — Incorrect.** `tmp_path` provides a temporary filesystem directory; it is not an output or logging capture fixture.
- **D — Incorrect.** `monkeypatch` changes attributes, mappings, environment variables, or paths temporarily; it does not serve as the dedicated log-capture fixture.

**Hint:** Match each fixture to the stream or resource it is designed to observe.

---

## Question 10 — subprocess error handling (True/false)

When `subprocess.run(..., check=True)` is used, a process that exits with a non-zero return code causes Python to raise `subprocess.CalledProcessError`.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** With `check=True`, `subprocess.run` checks the return code and raises `CalledProcessError` when it is non-zero.
- **B — Incorrect.** Without `check=True`, a non-zero exit status is normally reported in the returned `CompletedProcess`; enabling the check changes this behavior to an exception.

**Hint:** Compare the purpose of the `check` argument with simply inspecting `returncode`.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Dynamic dictionary views |
| 2 | A | functools / memoization |
| 3 | False | itertools.groupby |
| 4 | A | heapq |
| 5 | A | bisect |
| 6 | A, B, D | __slots__ |
| 7 | A | Structural pattern matching |
| 8 | C | Assignment expressions |
| 9 | A, B | pytest capture fixtures |
| 10 | True | subprocess error handling |

## Completion checklist

- [ ] I understand the difference between dictionary views and snapshots.
- [ ] I can use `functools.lru_cache` for memoization.
- [ ] I know that `itertools.groupby` groups consecutive equal keys.
- [ ] I can select the largest values with `heapq`.
- [ ] I understand left and right insertion points in `bisect`.
- [ ] I know the trade-offs of `__slots__`.
- [ ] I can read basic structural pattern matching.
- [ ] I can use the assignment expression operator.
- [ ] I can capture stdout and logs in pytest.
- [ ] I understand non-zero subprocess exit handling with `check=True`.
