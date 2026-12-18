# Python Week 001 — Quiz 21 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python semantics: dictionary insertion order after updating a key (Single-select)

Given this code, what is the order of the keys printed?

```python
data = {"alpha": 1, "beta": 2, "gamma": 3}
data["beta"] = 20
print(list(data))
```

A. ["alpha", "gamma", "beta"]  
B. ["beta", "alpha", "gamma"]  
C. ["alpha", "beta", "gamma"]  
D. The order is not guaranteed.

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** Updating an existing key does not remove and reinsert it at the end.
- **B — Incorrect.** Reassigning a value does not move the key to the beginning.
- **C — Correct.** Dictionaries preserve insertion order; assigning a new value to an existing key leaves its position unchanged.
- **D — Incorrect.** In modern Python, insertion order is a language guarantee, not merely an implementation detail.

**Hint:** Distinguish updating an existing key from deleting it and inserting it again.

### 2. OOP: classmethod inheritance and cls (Single-select)

Consider the following classes:

```python
class Base:
    @classmethod
    def identify(cls):
        return cls.__name__

class Child(Base):
    pass
```

What does `Child.identify()` return?

A. "Base"  
B. "Child"  
C. None  
D. It raises TypeError because Child does not override identify.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** A classmethod receives the class through which it was called, not necessarily the class where it was originally defined.
- **B — Correct.** Calling the inherited classmethod through Child binds cls to Child, so cls.__name__ is "Child".
- **C — Incorrect.** The method explicitly returns the class name.
- **D — Incorrect.** Classmethods are inherited like other methods and can be called by subclasses.

**Hint:** Remember what the first argument of a classmethod represents.

### 3. Python semantics: assignment expressions in comprehensions (Single-select)

What is the value of `last` after this code runs at module level?

```values = [1, 2, 3]
squares = [last := x * x for x in values]
print(last)
```

A. 1  
B. 4  
C. 9  
D. NameError, because assignment-expression targets in comprehensions are always local to the comprehension.

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** This is the value assigned during the first iteration, not the final one.
- **B — Incorrect.** This is the value assigned during the second iteration.
- **C — Correct.** The assignment expression updates last on each iteration; after the comprehension completes, it retains the last assigned value, 9.
- **D — Incorrect.** Unlike the comprehension's iteration variable, a walrus target in a comprehension binds in the containing scope, subject to the language's restrictions.

**Hint:** Compare the scope of the comprehension's loop variable with the target of the walrus operator.

### 4. Vector class: matrix multiplication operator (Single-select)

A Vector class uses the `@` operator to calculate the dot product of two vectors. Which special method implements this operator?

A. `__mul__`  
B. `__matmul__`  
C. `__pow__`  
D. `__mod__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __mul__ implements the * operator, commonly used for scalar or element-wise multiplication depending on the class design.
- **B — Correct.** __matmul__ implements the @ operator, which is commonly used for matrix multiplication and can be defined as a vector dot product in a custom Vector class.
- **C — Incorrect.** __pow__ implements exponentiation with **.
- **D — Incorrect.** __mod__ implements the modulo operator %.

**Hint:** Match the special method to the dedicated @ operator.

### 5. pytest: capturing standard output and error (Single-select)

A test needs to inspect text written by a function using `print()` and also verify output written to standard error. Which built-in pytest fixture is appropriate?

A. `caplog`  
B. `capsys`  
C. `tmp_path`  
D. `request`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** caplog captures logging records, not ordinary stdout/stderr writes.
- **B — Correct.** capsys captures writes to standard output and standard error and exposes them through readouterr().
- **C — Incorrect.** tmp_path provides a temporary directory for filesystem tests.
- **D — Incorrect.** request provides information about the requesting test or fixture context.

**Hint:** Think about the fixture that captures the two standard streams.

### 6. pytest: fixture scope and shared mutable state (Multi-select)

A fixture is declared with `scope="module"` and returns a mutable list. Which statements are correct? Select all that apply.

A. Tests in the same module that request the fixture may receive the same list instance.  
B. Mutations made by one test can affect another test that uses the same fixture instance.  
C. pytest automatically deep-copies the returned list for every test.  
D. A function-scoped fixture would normally create a fresh fixture result for each test that requests it.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** A module-scoped fixture is cached within its scope, so requesting tests in that module share the fixture result.
- **B — Correct.** Because the returned object is mutable and shared, a test can leave state that influences later tests.
- **C — Incorrect.** pytest does not automatically deep-copy fixture return values.
- **D — Correct.** Function scope gives each test its own fixture setup/result, which is often safer for mutable test data.

**Hint:** Scope controls fixture lifetime and caching; it does not make returned objects immutable.

### 7. Git workflow: reset versus revert (True / False)

If a commit has already been pushed to a shared branch and you want to undo its changes without rewriting the branch's existing history, `git revert` is generally the safer choice than `git reset`.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** git revert creates a new commit that applies the inverse of an earlier commit, preserving the existing shared history.
- **B — Incorrect.** git reset moves a branch reference and can rewrite the history expected by collaborators, especially when followed by a force push.

**Hint:** Choose the operation that records an undo as a new commit instead of moving the branch pointer backward.

### 8. Big O: membership testing in list versus set (Single-select)

You need to perform many membership checks against a collection of n distinct hashable values. Which statement best describes the typical average-case complexity?

A. Both list and set membership are O(1).  
B. List membership is O(log n), while set membership is O(n).  
C. List membership is O(n), while set membership is O(1) on average.  
D. Both list and set membership are O(log n).

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** A list generally scans elements until it finds a match or reaches the end.
- **B — Incorrect.** An ordinary list is not binary-searched, and set membership is typically constant-time on average.
- **C — Correct.** List membership requires a linear scan in the worst case; hash-based set membership is O(1) on average, though collisions can affect worst-case behavior.
- **D — Incorrect.** Neither operation has logarithmic average complexity under the stated ordinary usage.

**Hint:** Consider whether the container uses sequential scanning or hashing.

### 9. Two Sum: avoiding reuse of the same element (Multi-select)

For the input `[4, 3]` and target `8`, a Two Sum function must return no solution because one input element cannot be used twice. Which implementation choices help enforce this rule in a one-pass hash-map solution? Select all that apply.

A. Check whether the complement is already in the map before inserting the current element.  
B. Store only elements from earlier iterations in the lookup map.  
C. Insert the current element first, then immediately check for its complement, without checking indices.  
D. Store the original index with each previously seen value.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Searching before inserting ensures the current element cannot match itself through the entry being processed.
- **B — Correct.** The map represents only prior elements, so a match necessarily uses a different input position.
- **C — Incorrect.** Inserting first can allow an element to match itself when the target is twice its value.
- **D — Correct.** Keeping indices makes it possible to return the actual pair of distinct positions, not just the values.

**Hint:** Trace the map's contents at the moment the complement lookup happens.

### 10. Debugging: Python logging propagation (True / False)

A logger with `propagate = False` does not pass its records to ancestor loggers' handlers.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Disabling propagation stops records from being passed up the logger hierarchy to ancestor handlers.
- **B — Incorrect.** With propagation enabled (the usual default), records can be passed to handlers attached to ancestor loggers.

**Hint:** Think about whether the record travels upward through the logger hierarchy.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | C | Dictionary insertion order |
| 2 | B | Inherited classmethod binding |
| 3 | C | Assignment expression scope |
| 4 | B | Vector __matmul__ |
| 5 | B | pytest capsys |
| 6 | A, B, D | Fixture scope and mutable state |
| 7 | True | Git revert versus reset |
| 8 | C | List versus set membership |
| 9 | A, B, D | Two Sum distinct-index guarantee |
| 10 | True | Logger propagation |

## Completion checklist

- [ ] I know that updating an existing dictionary key does not change its insertion position.
- [ ] I understand how cls is bound when an inherited classmethod is called.
- [ ] I can reason about assignment-expression scope inside a comprehension.
- [ ] I can implement the @ operator with Vector.__matmul__.
- [ ] I can capture stdout and stderr with pytest capsys.
- [ ] I understand how fixture scope can expose tests to shared mutable state.
- [ ] I know when git revert is safer than git reset on shared history.
- [ ] I can compare list and set membership complexity.
- [ ] I can prevent a Two Sum implementation from reusing one element.
- [ ] I understand logger propagation in Python's logging hierarchy.
