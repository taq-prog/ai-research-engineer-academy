# Python Week 001 — Quiz 12 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

A fresh intermediate set with new scenarios. Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python semantics: exception handling order (Single-select)

What does this code print?

```python
try:
    value = int("12x")
except ValueError:
    print("value")
except Exception:
    print("general")
else:
    print("else")
finally:
    print("finally")
```

A. `value` followed by `finally`  
B. `general` followed by `finally`  
C. `else` followed by `finally`  
D. Only `finally`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** `int("12x")` raises `ValueError`; the matching handler runs, then `finally` runs during cleanup.
- **B — Incorrect.** The more specific `ValueError` handler matches first, so the general handler is skipped.
- **C — Incorrect.** The `else` block runs only when the `try` block completes without an exception.
- **D — Incorrect.** The matching `except` handler also runs; `finally` is not a replacement for exception handling.

**Hint:** Identify the exact exception type and remember that `else` is for the no-exception path.

### 2. OOP: class creation hooks (Single-select)

A metaclass needs to customize the namespace prepared for a class body before the class object is created. Which metaclass method provides that namespace?

A. `__prepare__`  
B. `__delattr__`  
C. `__instancecheck__`  
D. `__format__`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** A metaclass can define `__prepare__` to return the mapping used as the class body's local namespace.
- **B — Incorrect.** `__delattr__` customizes deletion of attributes.
- **C — Incorrect.** `__instancecheck__` customizes behavior of `isinstance()` for a class or ABC-related machinery.
- **D — Incorrect.** `__format__` customizes formatted string conversion for instances.

**Hint:** The hook runs before the class body is executed and prepares its namespace mapping.

### 3. Python semantics: nonlocal scope (Single-select)

What does this code print?

```python
def make_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

counter = make_counter()
print(counter(), counter())
```

A. `0 0`  
B. `1 1`  
C. `1 2`  
D. It raises `UnboundLocalError`

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** The nested function increments the enclosing variable before returning it.
- **B — Incorrect.** The closure retains the same enclosing `count`; it is not reset on each call.
- **C — Correct.** `nonlocal` binds assignment to the variable in the nearest enclosing function scope, so consecutive calls return 1 and 2.
- **D — Incorrect.** Without `nonlocal`, assignment would make `count` local and cause an error on the read; the declaration avoids that.

**Hint:** Follow the lifetime of the variable in the enclosing function after that function has returned.

### 4. Vector class: in-place addition (Single-select)

A custom Vector implements both `__add__` and `__iadd__`. What is the primary method Python tries for the statement `a += b`?

A. `__add__` only  
B. `__iadd__` first, with fallback behavior if it is unavailable  
C. `__radd__` only  
D. `__imul__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** `+=` has its own in-place operator hook; it does not always call `__add__` directly.
- **B — Correct.** Python tries `__iadd__`; if it is absent or returns `NotImplemented`, normal addition and rebinding behavior can be used as a fallback.
- **C — Incorrect.** `__radd__` is the reflected addition hook, not the primary in-place addition hook.
- **D — Incorrect.** `__imul__` implements in-place multiplication.

**Hint:** Match the augmented assignment operator to the special method with the extra “i”.

### 5. pytest: parametrized test IDs (Single-select)

You have a parametrized test with several cases and want readable names for each case in pytest output. Which parameter controls the human-readable IDs?

A. `ids`  
B. `scope`  
C. `autouse`  
D. `indirect`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The `ids` argument to `pytest.mark.parametrize` can provide readable identifiers for individual parameter sets.
- **B — Incorrect.** `scope` controls fixture lifetime, not parametrized test case names.
- **C — Incorrect.** `autouse` controls automatic fixture use.
- **D — Incorrect.** `indirect` routes parameter values through fixtures; it does not name test cases.

**Hint:** Look for the argument whose name directly describes labels or identifiers.

### 6. pytest: fixture dependency and teardown (Multi-select)

A fixture uses another fixture and must release a resource even if the test raises an exception. Which statements are correct? Select all that apply.

A. A fixture can request another fixture by listing it as a function parameter.  
B. Code after a fixture's `yield` runs during teardown after the test using the fixture completes.  
C. Teardown code after `yield` is skipped whenever the test fails.  
D. Fixture dependencies allow pytest to manage setup and teardown order.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Pytest resolves fixture dependencies from the fixture function's parameters.
- **B — Correct.** For a yield fixture, code after `yield` is the teardown portion and is run when pytest finalizes that fixture.
- **C — Incorrect.** Teardown is designed to run even when the test fails, subject to setup having reached the yield point.
- **D — Correct.** Pytest uses the dependency graph and scopes to determine a valid setup and teardown order.

**Hint:** Consider what pytest guarantees when a test fails after fixture setup has completed.

### 7. Git workflow: revert a merge commit (True / False)

Reverting a merge commit generally requires specifying a mainline parent with `git revert -m`, because Git needs to know which parent should be treated as the mainline.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** A merge has multiple parents; `-m` selects the parent whose line of development is considered the mainline for the inverse change.
- **B — Incorrect.** Without selecting a mainline parent, Git cannot determine the intended baseline for reverting the merge commit.

**Hint:** A merge commit has more than one parent, unlike an ordinary commit.

### 8. Big O: sorting plus scanning (Single-select)

An algorithm sorts n values in O(n log n) time and then performs one linear scan in O(n). What is its overall time complexity?

A. O(n)  
B. O(n log n)  
C. O(n²)  
D. O(log n)

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** The sorting step is asymptotically larger than the linear scan.
- **B — Correct.** The total is O(n log n + n), which simplifies to O(n log n) because the dominant term grows faster.
- **C — Incorrect.** Neither step is quadratic, and adding their costs does not produce O(n²).
- **D — Incorrect.** Sorting n arbitrary values is not generally logarithmic.

**Hint:** Add the costs of sequential phases, then keep the dominant asymptotic term.

### 9. Two Sum: duplicate values (Multi-select)

For the input `nums = [3, 3]` and `target = 6`, which statements about a correct index-returning Two Sum implementation are true? Select all that apply.

A. The answer must use two different indices.  
B. A one-pass hash-map implementation that checks for the complement before inserting the current value can return the pair `[0, 1]`.  
C. Converting the input to a set is always safe because duplicate values are irrelevant.  
D. A solution may store the first index for value 3 and match it when the second 3 is visited.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** The same array element cannot be used twice; the two occurrences are distinct elements at indices 0 and 1.
- **B — Correct.** At index 0, no complement has been seen, so the value is stored; at index 1, the earlier 3 is found and the pair is returned.
- **C — Incorrect.** A set collapses the two occurrences into one and loses the index/occurrence information required by the problem.
- **D — Correct.** Retaining the first occurrence's index is sufficient for this input, and the second occurrence completes the pair.

**Hint:** Distinguish equal values from identical array positions.

### 10. Debugging: assertions and optimized mode (True / False)

Python's `assert` statements are intended for internal debugging and invariants; running Python with optimization can remove assert statements, so they should not be used as the only validation for user input.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Assertions may be disabled with optimization, so program correctness and user-input validation must not depend on them.
- **B — Incorrect.** Treating assert as a guaranteed runtime validation mechanism ignores Python's optimization behavior.

**Hint:** Ask whether an assertion is a debugging aid or a mandatory runtime check.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | Exception handling |
| 2 | A | Metaclass namespace |
| 3 | C | nonlocal / closures |
| 4 | B | Vector / __iadd__ |
| 5 | A | pytest parametrization IDs |
| 6 | A, B, D | Fixture dependencies and teardown |
| 7 | True | Git revert merge |
| 8 | B | Big O / sorting and scanning |
| 9 | A, B, D | Two Sum duplicates |
| 10 | True | Assertions and debugging |

## Completion checklist

- [ ] I can trace exception handlers, else, and finally.
- [ ] I know when a metaclass uses __prepare__.
- [ ] I understand how nonlocal updates a closure variable.
- [ ] I can explain the fallback behavior of augmented assignment.
- [ ] I can add readable IDs to parametrized pytest cases.
- [ ] I understand fixture dependencies and teardown after failures.
- [ ] I know why reverting a merge commit needs a mainline parent.
- [ ] I can combine sequential complexity costs.
- [ ] I can reason about duplicate values without losing original indices.
- [ ] I know why assert is not suitable for mandatory input validation.
