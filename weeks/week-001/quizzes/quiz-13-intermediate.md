# Python Week 001 — Quiz 13 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

This is a fresh set of practical questions. Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python semantics: generator exhaustion (Single-select)

What does this code print?

```python
values = (x * 2 for x in range(3))
first = list(values)
second = list(values)
print(first, second)
```

A. `[0, 2, 4] [0, 2, 4]`  
B. `[0, 2, 4] []`  
C. `[] [0, 2, 4]`  
D. It raises `RuntimeError`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** A generator is an iterator that yields each item once; it is not automatically replayable.
- **B — Correct.** The first `list()` consumes all yielded values. The second conversion sees an exhausted generator and produces an empty list.
- **C — Incorrect.** The generator is not consumed before the first conversion.
- **D — Incorrect.** Exhausting a generator and iterating it again is valid; it simply yields no more values.

**Hint:** Think about whether a generator expression creates a reusable collection or a one-shot iterator.

### 2. OOP: property overriding (Single-select)

A base class defines a read-only property named `status`. A subclass wants to provide a writable version of that property while retaining the base property's getter. Which approach is appropriate?

A. Define a new unrelated instance attribute named `status` in the subclass.  
B. Use the inherited property's `setter` decorator in the subclass to define a setter.  
C. Override `__iter__` in the subclass.  
D. Call `super().__init_subclass__()` from the instance setter.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** A property is a data descriptor; ordinary instance assignment does not simply replace it with an instance attribute.
- **B — Correct.** The subclass can define `@Base.status.setter` and provide a setter while reusing the inherited getter.
- **C — Incorrect.** `__iter__` controls iteration and is unrelated to property assignment.
- **D — Incorrect.** `__init_subclass__` is a class-creation hook, not a method to invoke for setting an instance property.

**Hint:** The `property` object provides a decorator specifically for adding a setter.

### 3. Python semantics: dictionary merge operator (Single-select)

What is the value of `merged`?

```python
defaults = {"timeout": 10, "retries": 2}
custom = {"timeout": 5, "region": "eu"}
merged = defaults | custom
```

A. `{"timeout": 10, "retries": 2, "region": "eu"}`  
B. `{"timeout": 5, "retries": 2, "region": "eu"}`  
C. `{"timeout": 5, "region": "eu"}`  
D. It raises `TypeError` because dictionaries cannot be merged with `|`.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** For duplicate keys, the right-hand dictionary's value takes precedence.
- **B — Correct.** The merge creates a new dictionary containing keys from both operands; `custom["timeout"]` overrides the left-hand value.
- **C — Incorrect.** Keys that appear only in `defaults`, such as `retries`, are retained.
- **D — Incorrect.** The dictionary union operator `|` is supported in modern Python versions.

**Hint:** For a duplicate key, ask which operand is on the right.

### 4. Vector class: ordering comparisons (Single-select)

A Vector class should support lexicographic ordering so that `a < b` compares component sequences in order. Which special method corresponds directly to the less-than operator?

A. `__lt__`  
B. `__le__`  
C. `__contains__`  
D. `__cmp__`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Python dispatches the less-than operator to `__lt__` (subject to reflected comparison behavior).
- **B — Incorrect.** `__le__` implements less-than-or-equal (`<=`).
- **C — Incorrect.** `__contains__` implements membership testing with `in`.
- **D — Incorrect.** Python 3 does not use the old `__cmp__` protocol for rich comparisons.

**Hint:** Match the operator's English name to the rich-comparison method suffix.

### 5. pytest: monkeypatching working directory (Single-select)

A test must temporarily change the current working directory and have pytest restore it automatically afterward. Which monkeypatch method is designed for changing the process working directory?

A. `monkeypatch.chdir(path)`  
B. `monkeypatch.syspath_prepend(path)`  
C. `monkeypatch.setitem(os.getcwd(), path)`  
D. `monkeypatch.undo(path)`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** `monkeypatch.chdir(path)` changes the current working directory and pytest restores the previous directory when the fixture is undone.
- **B — Incorrect.** `syspath_prepend` modifies Python's import search path, not the process working directory.
- **C — Incorrect.** `os.getcwd()` returns a string; it is not a mapping that can be updated with `setitem`.
- **D — Incorrect.** `undo()` reverts monkeypatch changes; it does not accept a directory path to change into.

**Hint:** Find the monkeypatch helper whose name is the same as the standard-library operation's effect.

### 6. pytest: temporary directories and cleanup (Multi-select)

A test writes files and must avoid leaving artifacts in the repository. Which statements about pytest's `tmp_path` fixture are correct? Select all that apply.

A. It provides a unique temporary directory as a `pathlib.Path` object for a test invocation.  
B. Tests can create files inside it using normal `Path` methods.  
C. It always points to the repository's current working directory.  
D. Pytest manages the temporary directory lifecycle, so tests should not rely on its contents persisting between test invocations.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** `tmp_path` supplies a `pathlib.Path` representing a temporary directory associated with the test.
- **B — Correct.** It is a normal path object, so methods such as `write_text()` and `mkdir()` can be used.
- **C — Incorrect.** The fixture is specifically for temporary storage, not the project root or current working directory.
- **D — Correct.** Temporary paths are managed by pytest; tests should be isolated and should not depend on artifacts surviving across runs.

**Hint:** Think of a per-test temporary filesystem location, not a shared project folder.

### 7. Git workflow: reflog recovery (True / False)

If a local branch was accidentally reset and its previous commit is no longer referenced by the branch name, `git reflog` may help locate the earlier branch tip so it can be recovered.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** The reflog records recent updates to references such as HEAD and branch tips; a previous commit can often be found and used to restore a branch.
- **B — Incorrect.** Reflog entries can preserve a local record of where a reference pointed before a reset, until those entries expire and unreachable objects are pruned.

**Hint:** Look for Git's local history of reference movements, not the commit graph alone.

### 8. Big O: binary search on a linked list (Single-select)

Binary search is applied to a singly linked list with n elements. Each midpoint lookup requires traversing from the head because random access is unavailable. What is the typical overall time complexity of this implementation?

A. O(1)  
B. O(log n)  
C. O(n)  
D. O(n log n)

**Correct answer: D**

**Option explanations:**
- **A — Incorrect.** Finding a midpoint is not constant time in a singly linked list.
- **B — Incorrect.** The number of search decisions is logarithmic, but each midpoint access itself requires traversal.
- **C — Incorrect.** A single traversal is O(n), but repeatedly traversing to each midpoint across logarithmically many iterations yields a larger bound.
- **D — Correct.** There are O(log n) binary-search iterations, and a midpoint lookup can cost O(n), giving O(n log n) for this straightforward linked-list implementation.

**Hint:** Include the cost of accessing the midpoint, not just the number of comparisons.

### 9. Two Sum: output contract (Multi-select)

A Two Sum function is used by other code and its contract says it must return a pair of original indices, or `None` if no pair exists. Which design choices preserve that contract? Select all that apply.

A. Return `None` explicitly after the scan if no pair is found.  
B. Return the two values instead of their indices because callers can always infer the indices.  
C. Return indices from the original input, even if an internal sorted representation is used.  
D. Return an empty list for the no-solution case without documenting a contract change.

**Correct answers: A, C**

**Option explanations:**
- **A — Correct.** An explicit `None` makes the no-solution behavior match the stated contract.
- **B — Incorrect.** Values do not uniquely identify occurrences when duplicates exist, so callers may not be able to reconstruct the original indices.
- **C — Correct.** Internal transformations are fine as long as the externally visible result uses the original positions.
- **D — Incorrect.** An empty list is a different return value from `None`; changing it silently breaks the documented API contract.

**Hint:** Focus on what callers are promised, not on the internal data structure used by the algorithm.

### 10. Debugging: logging levels (True / False)

In Python's standard logging module, a logger configured at level `WARNING` normally filters out `DEBUG` and `INFO` records while allowing `WARNING` and higher-severity records.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** The configured threshold filters records below the selected level; WARNING, ERROR, and CRITICAL meet a WARNING threshold.
- **B — Incorrect.** DEBUG and INFO are lower-severity levels than WARNING and are normally filtered out at that threshold.

**Hint:** The logging level acts as a minimum severity threshold.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Generator exhaustion |
| 2 | B | Inherited property setter |
| 3 | B | Dictionary union |
| 4 | A | Vector / rich comparison |
| 5 | A | pytest monkeypatch.chdir |
| 6 | A, B, D | pytest tmp_path |
| 7 | True | Git reflog recovery |
| 8 | D | Big O / linked-list binary search |
| 9 | A, C | Two Sum API contract |
| 10 | True | Logging levels |

## Completion checklist

- [ ] I understand that generators are one-shot iterators.
- [ ] I can extend an inherited property with a setter.
- [ ] I know how dictionary union resolves duplicate keys.
- [ ] I can map rich comparison operators to Vector special methods.
- [ ] I can change the working directory safely in pytest with monkeypatch.
- [ ] I can use tmp_path for isolated filesystem tests.
- [ ] I know how reflog can help recover a previous local branch tip.
- [ ] I account for random-access costs when analyzing binary search.
- [ ] I preserve a function's documented return contract in Two Sum.
- [ ] I understand logging severity thresholds.
