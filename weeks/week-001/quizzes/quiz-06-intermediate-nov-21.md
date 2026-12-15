# Python Week 001 — Quiz 5 (10 новых вопросов) (Intermediate)

**Original date:** 21 November 2026  
**Level:** Intermediate  
**Questions:** 10  
**Formats:** Single-select, multi-select, true/false

This is the original November 21 quiz, preserved as a separate historical quiz file. It is kept distinct from the later Quiz 5 so both versions remain available.

---

## Question 1 — Python semantics (Single-select)

What does `list(g)` return in this code?

```python
values = [1, 2]
g = (x * 10 for x in values)
values.append(3)
result = list(g)
```

A. `[10, 20]`  
B. `[10, 20, 30]`  
C. `[30]`  
D. `[]`

**Correct answer: B**

**Hint:** A generator expression is lazy. When does it start consuming the source iterable?

**Option explanations:**
- **A — Incorrect.** The generator does not compute values when it is created. It starts reading the source list when iteration begins, after the third element has been appended.
- **B — Correct.** The generator expression is lazy and reads the source list during iteration. At that point the list contains 1, 2, and 3.
- **C — Incorrect.** The generator does not start from the most recently appended element; it iterates from the beginning.
- **D — Incorrect.** Creating a generator does not eagerly compute values, but consuming it later does execute the expression for available elements.

---

## Question 2 — OOP / properties (Single-select)

Consider this class:

```python
class Temperature:
    def __init__(self):
        self._celsius = 20

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Invalid temperature")
        self._celsius = value

t = Temperature()
t.celsius = -300
```

What happens at the last line?

A. The value becomes -300.  
B. A `ValueError` is raised and the value remains 20.  
C. An `AttributeError` is raised.  
D. The assignment is silently ignored.

**Correct answer: B**

**Hint:** Which method is called when assigning through a property, and in what order do its statements execute?

**Option explanations:**
- **A — Incorrect.** The setter does not assign unconditionally; it validates the value first.
- **B — Correct.** Assignment invokes the property setter. Since -300 is below -273.15, it raises `ValueError` before changing `_celsius`.
- **C — Incorrect.** The property exists and has a setter, so this assignment uses that method.
- **D — Incorrect.** The setter explicitly raises `ValueError` for an invalid value; Python does not silently ignore it.

---

## Question 3 — Debugging / exception chaining (Single-select)

What does `raise DomainError("Invalid input") from exc` do inside an exception handler?

A. Completely removes the original exception from the traceback.  
B. Sets the original exception as the explicit cause of the new exception.  
C. Automatically retries the original operation.  
D. Suppresses both exceptions.

**Correct answer: B**

**Hint:** How can you preserve debugging context when converting a low-level error into a domain-specific exception?

**Option explanations:**
- **A — Incorrect.** The original exception is retained as the cause; `from` does not erase its history.
- **B — Correct.** `raise ... from exc` sets an explicit exception cause through `__cause__), preserving context when translating errors.
- **C — Incorrect.** Exception chaining does not retry an operation. Retrying requires separate logic.
- **D — Incorrect.** The statement raises a new exception with a linked cause; it does not suppress the errors.

---

## Question 4 — Vector class / augmented assignment (Multi-select)

A `Vector` class implements `__add__`, which returns a new Vector and does not mutate its operands. It does not implement `__iadd__`.

```python
v1 = Vector([1, 2])
alias = v1
v2 = Vector([3, 4])
v1 += v2
```

Which statements are true? Select all that apply.

A. `v1` will refer to a new Vector.  
B. `alias` will continue to refer to the original Vector.  
C. `alias.values` will remain `[1, 2]`.  
D. Python will necessarily raise `TypeError`.

**Correct answers: A, B, C**

**Hint:** Separate calculating the result from rebinding a variable name. Which variables still point to the original object?

**Option explanations:**
- **A — Correct.** If `__iadd__` is absent, Python can fall back to `__add__`. The result is then assigned back to `v1`.
- **B — Correct.** `__add__` creates a new object without mutating the original. Rebinding `v1` does not change the reference stored in `alias`.
- **C — Correct.** The original object remains unchanged, so `alias` still observes components `[1, 2]`. The new result has components `[4, 6]`.
- **D — Incorrect.** Missing `__iadd__` does not itself cause an error; Python can use `__add__` as a fallback for augmented assignment.

---

## Question 5 — pytest / monkeypatch (Single-select)

A pytest test uses the `monkeypatch` fixture:

```python
def test_config(monkeypatch):
    monkeypatch.setenv("APP_MODE", "test")
    assert os.environ["APP_MODE"] == "test"
```

What happens to the environment variable after the test finishes?

A. It remains set to `test` until the process exits.  
B. pytest restores the original environment state.  
C. The variable is deleted regardless of its previous state.  
D. The change is rolled back immediately after the assertion.

**Correct answer: B**

**Hint:** How do pytest fixtures manage temporary state changes and cleanup?

**Option explanations:**
- **A — Incorrect.** `monkeypatch` automatically restores modified state after the test, so the change should not remain globally.
- **B — Correct.** The fixture tracks changes and performs cleanup after the test, restoring the previous environment state.
- **C — Incorrect.** The previous value is restored. If the variable existed before the test, its original value returns.
- **D — Incorrect.** Fixture cleanup happens after the test finishes, not immediately after an assertion.

---

## Question 6 — Git workflow / stash (True/false)

By default, `git stash push` also saves all untracked files.

A. True  
B. False

**Correct answer: B — False**

**Hint:** Distinguish tracked, modified, and untracked files. Does Git handle them the same way?

**Option explanations:**
- **A — Incorrect.** This statement is false. A normal `git stash push` does not include untracked files; use `-u` or `--include-untracked` to include them.
- **B — Correct.** By default, `git stash push` saves changes to tracked files. Untracked files must be included explicitly with `-u` or `--include-untracked`.

---

## Question 7 — Two Sum / sorting and original indices (Single-select)

You want to solve Two Sum using sorting and two pointers, but the required output is the original indices. Which approach preserves correctness?

A. Sort `nums` and return the positions in the sorted array.  
B. Sort pairs of `(value, original_index)`, then use two pointers.  
C. Sort `nums`, then use `index()` to find the indices of the two values.  
D. Use two pointers directly on the unsorted `nums`.

**Correct answer: B**

**Hint:** Sorting changes element positions. How can you preserve metadata needed after transforming the data?

**Option explanations:**
- **A — Incorrect.** Positions after sorting do not necessarily match the original indices, so this can violate the Two Sum contract.
- **B — Correct.** Each pair preserves the association between a value and its original index. Once the values are found, return their stored original indices.
- **C — Incorrect.** With duplicate values, `index()` returns the first matching position. This can reuse the same index or produce an incorrect pair.
- **D — Incorrect.** The two-pointer sum strategy relies on sorted values. Without sorting, pointer movement does not guarantee a correct search.

---

## Question 8 — Python dictionary / Big O (Single-select)

For a Python dictionary, what is the usual time complexity of `key in mapping` when using a hash table?

A. Always `O(log n)`.  
B. `O(1)` on average, `O(n)` in the worst case.  
C. Always `O(n)`.  
D. `O(n log n)` on average.

**Correct answer: B**

**Hint:** Separate expected performance from worst-case performance. What role do hash collisions play?

**Option explanations:**
- **A — Incorrect.** Logarithmic lookup is associated with structures such as balanced search trees, not the usual hash-table model.
- **B — Correct.** A good distribution of hash values gives expected constant-time lookup. Many collisions can degrade lookup to linear time.
- **C — Incorrect.** Linear time does not describe the normal dictionary lookup case; hashing usually identifies a bucket directly.
- **D — Incorrect.** Sorting is not performed during an ordinary dictionary membership check.

---

## Question 9 — Context managers / exception handling (Multi-select)

Consider this context manager:

```python
class Manager:
    def __enter__(self):
        return "resource"

    def __exit__(self, exc_type, exc_value, traceback):
        return True
```

Which statements about `with Manager() as value:` are true? Select all that apply.

A. `value` receives the result of `__enter__`.  
B. `__exit__` is called when leaving the `with` block.  
C. Returning `True` from `__exit__` can suppress an exception raised inside the block.  
D. `__exit__` is called only if an exception occurs inside the block.

**Correct answers: A, B, C**

**Hint:** Follow the context manager lifecycle: entering, executing the body, and exiting — both on success and on exception.

**Option explanations:**
- **A — Correct.** The result of `__enter__` is assigned to the variable after `as`. Here, `value` is the string `"resource"`.
- **B — Correct.** Python calls `__exit__` when the block ends, including when an exception occurs inside it.
- **C — Correct.** If an exception occurred, a truthy return value from `__exit__` tells Python that the exception has been handled and should not propagate.
- **D — Incorrect.** `__exit__` is called on normal exit too. In that case, its exception-related arguments are `None`.

---

## Question 10 — Python semantics / eager argument evaluation (True/false)

In Python, the expression `mapping.get("key", expensive_default())` evaluates `expensive_default()` even if `"key"` is already present in the dictionary.

A. True  
B. False

**Correct answer: A — True**

**Hint:** Recall the evaluation order for arguments in an ordinary Python function call.

**Option explanations:**
- **A — Correct.** Function arguments are evaluated before the function is called. Therefore, `expensive_default()` runs before `get` checks whether the key exists.
- **B — Incorrect.** `dict.get` does not lazily evaluate its default argument. Python evaluates all call arguments first, including `expensive_default()`.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Generator laziness |
| 2 | B | Properties / validation |
| 3 | B | Exception chaining |
| 4 | A, B, C | Vector / augmented assignment |
| 5 | B | pytest monkeypatch |
| 6 | False | Git stash |
| 7 | B | Two Sum / sorting |
| 8 | B | Dictionary complexity |
| 9 | A, B, C | Context managers |
| 10 | True | Argument evaluation |

## Completion checklist

- [ ] I understand when generator expressions evaluate their source.
- [ ] I can use properties to validate attribute assignment.
- [ ] I understand explicit exception chaining.
- [ ] I can explain augmented assignment fallback and object aliasing.
- [ ] I know how pytest monkeypatch restores environment state.
- [ ] I know how to stash untracked files.
- [ ] I can preserve original indices when sorting Two Sum inputs.
- [ ] I understand average and worst-case dictionary lookup complexity.
- [ ] I understand context manager cleanup and exception suppression.
- [ ] I know that function-call arguments are evaluated eagerly.
