# Python Week 001 — Quiz 11 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

This set introduces fresh scenarios and avoids repeating the earlier quiz questions. Choose one answer for single-select questions and every correct answer for multi-select questions.

---

## Questions

### 1. OOP: descriptor protocol (Single-select)

A reusable class-level object should validate values whenever an instance attribute is assigned. Which descriptor method is called for an assignment such as `account.limit = 100`?

A. `__getattribute__`  
B. `__set__`  
C. `__iter__`  
D. `__set_name__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** `__getattribute__` customizes attribute access; it is not the descriptor assignment hook.
- **B — Correct.** A data descriptor implementing `__set__` can intercept assignment and validate or transform the value.
- **C — Incorrect.** `__iter__` provides an iterator for an object.
- **D — Incorrect.** `__set_name__` is called when the owning class is created and the descriptor is assigned a name; it is not called for each instance assignment.

**Hint:** Find the descriptor hook whose name corresponds to setting an attribute.

### 2. Python object creation: __new__ and __init__ (Single-select)

Which statement best describes the difference between `__new__` and `__init__`?

A. `__init__` creates the instance, while `__new__` only validates it.  
B. `__new__` creates and returns an instance; `__init__` initializes an already-created instance.  
C. Both methods must explicitly return the instance.  
D. `__new__` is called only when an object is deserialized.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** The roles are reversed: instance creation is handled by `__new__`.
- **B — Correct.** `__new__` is responsible for creating the object and returns it; when it returns an instance of the class, `__init__` initializes that instance.
- **C — Incorrect.** `__init__` must return `None`; returning another value raises `TypeError`.
- **D — Incorrect.** `__new__` participates in ordinary instance construction, not only deserialization.

**Hint:** One method allocates/returns the object; the other configures its state.

### 3. Python functions: functools.partial (Single-select)

What does this code produce?

```python
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(square(5))
```

A. `7`  
B. `10`  
C. `25`  
D. It raises `TypeError` because partial cannot bind keyword arguments.

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** The function performs exponentiation, not addition.
- **B — Incorrect.** The function does not multiply the arguments together.
- **C — Correct.** `partial` creates a callable with `exponent=2` pre-bound, so `square(5)` evaluates to `5 ** 2`.
- **D — Incorrect.** `functools.partial` supports binding positional and keyword arguments.

**Hint:** Treat `partial` as creating a new callable with some arguments already supplied.

### 4. Vector class: indexing and slicing (Single-select)

A custom `Vector` stores components in `self.values`. You want both `vector[2]` and `vector[1:3]` to work by delegating to that stored sequence. Which special method should you implement?

A. `__getitem__`  
B. `__setattr__`  
C. `__call__`  
D. `__index__`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Python calls `__getitem__` for subscription syntax; the key can be an integer or a `slice` object.
- **B — Incorrect.** `__setattr__` customizes attribute assignment, such as `vector.values = ...`.
- **C — Incorrect.** `__call__` makes an instance callable with function-call syntax.
- **D — Incorrect.** `__index__` converts an object to an integer index; it does not implement subscription on the Vector itself.

**Hint:** The same data-model method receives either an integer key or a slice object.

### 5. pytest: checking warnings (Single-select)

A function is expected to emit a `DeprecationWarning`. Which pytest construct is intended to assert that the warning is raised?

A. `pytest.raises(DeprecationWarning)`  
B. `pytest.warns(DeprecationWarning)`  
C. `pytest.skip(DeprecationWarning)`  
D. `pytest.fail(DeprecationWarning)`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** `pytest.raises` checks for exceptions, while a warning is not normally raised as an exception.
- **B — Correct.** `pytest.warns` is a context manager that verifies the expected warning occurs in the enclosed code.
- **C — Incorrect.** `pytest.skip` marks a test as skipped; it does not inspect warnings.
- **D — Incorrect.** `pytest.fail` explicitly fails a test and does not assert warning behavior.

**Hint:** Pytest has a dedicated helper for warnings, separate from its exception assertion helper.

### 6. pytest: approximate numeric comparisons (Multi-select)

A calculation uses floating-point arithmetic, and the expected result is mathematically 0.3. Which statements about `pytest.approx` are correct? Select all that apply.

A. `assert actual == pytest.approx(0.3)` allows a small comparison tolerance.  
B. `pytest.approx` can be used with supported sequences such as lists.  
C. `pytest.approx` changes the stored value of `actual` to the expected value.  
D. It is useful when exact binary floating-point equality is not appropriate.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** The comparison succeeds when the actual value is within the configured tolerance of the expected value.
- **B — Correct.** Pytest supports approximate comparisons for several collection types, including lists and tuples of numbers.
- **C — Incorrect.** Approximate comparison does not mutate either operand or round the stored value.
- **D — Correct.** Many decimal fractions cannot be represented exactly in binary floating-point, so a tolerance-based assertion is often appropriate.

**Hint:** Think comparison tolerance, not value conversion or mutation.

### 7. Git workflow: annotated tags (True / False)

An annotated Git tag stores metadata such as the tagger, date, message, and optionally a cryptographic signature; a lightweight tag is essentially just a reference to a commit.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Annotated tags are full Git objects containing tag metadata and can be signed.
- **B — Incorrect.** This describes the distinction in reverse only if lightweight tags are mistaken for full tag objects; lightweight tags do not carry the same metadata object.

**Hint:** Compare a named reference to a commit with a separate tag object containing release information.

### 8. Big O: queue operations (Single-select)

A program repeatedly removes the first item from a Python list using `pop(0)`. It processes n items this way. What is the overall time complexity of removing all n items, ignoring the cost of processing each item?

A. O(1)  
B. O(log n)  
C. O(n)  
D. O(n²)

**Correct answer: D**

**Option explanations:**
- **A — Incorrect.** Removing the first element shifts the remaining elements, so one operation is not constant time.
- **B — Incorrect.** List front removal is not a logarithmic operation.
- **C — Incorrect.** A single traversal is O(n), but this sequence performs removals whose shifting costs decrease from roughly n to 1.
- **D — Correct.** The total work is proportional to `(n-1) + (n-2) + ... + 1`, which is O(n²). A `collections.deque` is generally a better queue when frequent front removals are needed.

**Hint:** Sum the cost of every front removal rather than analyzing only one call.

### 9. Two Sum: preserving original indices (Multi-select)

You receive an unsorted list of values, and the function must return the original indices of two elements that sum to the target. Which approaches can preserve the correct original indices? Select all that apply.

A. Store each value together with its original index before sorting, then use a two-pointer scan.  
B. Sort the values and return their positions in the sorted list as if they were original indices.  
C. Use a hash map from previously seen values to their original indices while scanning the original list.  
D. Replace the input with a set and return the positions of two matching values.

**Correct answers: A, C**

**Option explanations:**
- **A — Correct.** Pairing each value with its original index preserves the mapping after sorting; the two-pointer scan can return the saved indices.
- **B — Incorrect.** Sorting changes positions, so sorted positions are not necessarily the indices in the original input.
- **C — Correct.** The hash map records original indices directly during the scan, so no index reconstruction is needed.
- **D — Incorrect.** A set removes duplicates and does not preserve the required index mapping; it also cannot represent two equal values as separate occurrences.

**Hint:** The algorithm must retain occurrence identity, not just the numeric values.

### 10. Debugging: warnings and their origin (True / False)

If Python displays a warning, it always means execution has failed and the current function will immediately stop.

A. True  
B. False

**Correct answer: B — False**

**Option explanations:**
- **A — Incorrect.** Warnings normally report a condition worth attention but do not automatically stop execution.
- **B — Correct.** By default, warnings are reported according to the warning filters and execution usually continues. Applications or test configurations can choose to turn selected warnings into exceptions.

**Hint:** Distinguish a diagnostic warning from an exception that interrupts normal control flow.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Descriptor protocol |
| 2 | B | Object construction |
| 3 | C | functools.partial |
| 4 | A | Vector / __getitem__ |
| 5 | B | pytest.warns |
| 6 | A, B, D | pytest.approx |
| 7 | True | Annotated Git tags |
| 8 | D | Big O / list queue |
| 9 | A, C | Two Sum / original indices |
| 10 | False | Warnings / debugging |

## Completion checklist

- [ ] I can explain how descriptors intercept attribute assignment.
- [ ] I understand the distinct roles of `__new__` and `__init__`.
- [ ] I can use `functools.partial` to create a specialized callable.
- [ ] I know how to implement indexing and slicing in a custom Vector.
- [ ] I can assert warnings with pytest.
- [ ] I can use `pytest.approx` for floating-point comparisons.
- [ ] I understand annotated versus lightweight Git tags.
- [ ] I can calculate the total cost of repeated list front removals.
- [ ] I can preserve original indices in Two Sum implementations.
- [ ] I can distinguish warnings from exceptions while debugging.
