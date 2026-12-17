# Python Week 001 — Quiz 18 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python semantics: generator expressions and variable binding (Single-select)

What does this code print?

```python
functions = (lambda: value for value in range(3))
results = [function() for function in functions]
print(results)
```

A. [0, 1, 2]  
B. [2, 2, 2]  
C. [0, 0, 0]  
D. It raises NameError.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Each lambda is created and called during the same iteration of the generator expression's consumption. At each call, value still refers to that iteration's current binding.
- **B — Incorrect.** This is a common result when lambdas are stored and called only after a loop has finished; here each function is called immediately by the list comprehension.
- **C — Incorrect.** The loop variable is updated for each iteration before the corresponding function is called.
- **D — Incorrect.** The lambda resolves value from the generator expression's scope, where it is bound during iteration.

**Hint:** Pay attention to when each lambda is invoked, not just when it is created.

### 2. OOP: __new__ versus __init__ (Single-select)

Which statement best describes the difference between `__new__` and `__init__` in Python?

A. __init__ creates the instance, while __new__ initializes its attributes.  
B. __new__ creates and returns an instance; __init__ initializes that already-created instance.  
C. Both methods must always return the instance.  
D. __new__ is called only for class methods.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** The responsibilities are reversed: object creation is handled by __new__, while __init__ initializes the returned instance.
- **B — Correct.** __new__ is responsible for creating the object and returning it; __init__ receives the instance and initializes it.
- **C — Incorrect.** __init__ must return None; returning another value causes TypeError. __new__ returns the instance or potentially an object of another type.
- **D — Incorrect.** __new__ is a special method involved in instance construction, not a class method that users call only in class-method workflows.

**Hint:** Separate allocation/construction from post-creation initialization.

### 3. Python semantics: functools.partial (Single-select)

What is the purpose of `functools.partial`?

A. It runs a function in a separate thread.  
B. It creates a new callable with some arguments of the original function already fixed.  
C. It caches every result returned by a function.  
D. It converts a synchronous function into an async function.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Thread execution is unrelated to partial application.
- **B — Correct.** partial returns a callable that remembers supplied positional and keyword arguments and accepts the remaining arguments later.
- **C — Incorrect.** Result caching is provided by tools such as functools.lru_cache or functools.cache.
- **D — Incorrect.** partial does not change a function's synchronous or asynchronous nature.

**Hint:** Think about preparing a function for later calls by pre-filling part of its argument list.

### 4. Vector class: implementing indexed access (Single-select)

A Vector stores components in a tuple named `_components`. Which implementation provides ordinary indexing and slicing such as `v[0]` and `v[1:3]`?

A. `def __getitem__(self, index): return self._components[index]`  
B. `def __iter__(self, index): return self._components[index]`  
C. `def __len__(self, index): return self._components[index]`  
D. `def __contains__(self, index): return self._components[index]`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** __getitem__ receives the index or slice object and delegates to the underlying tuple.
- **B — Incorrect.** __iter__ takes no index and returns an iterator.
- **C — Incorrect.** __len__ takes no index and returns the number of components.
- **D — Incorrect.** __contains__ implements membership testing, not indexed retrieval.

**Hint:** Match the special method to the square-bracket subscription operation.

### 5. pytest: asserting warnings (Single-select)

A function is expected to emit a specific warning while still returning a valid result. Which pytest helper is designed to assert that a warning was emitted?

A. `pytest.raises()`  
B. `pytest.warns()`  
C. `pytest.approx()`  
D. `pytest.fail()`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** raises checks that an exception is raised; warnings are not exceptions in the same sense.
- **B — Correct.** pytest.warns captures and asserts that a warning of the expected category was emitted.
- **C — Incorrect.** approx compares floating-point values with a tolerance.
- **D — Incorrect.** fail explicitly fails a test and does not capture warnings.

**Hint:** Choose the helper whose name matches the event being tested.

### 6. pytest: approximate floating-point comparison (Multi-select)

Which statements about `pytest.approx` are correct? Select all that apply.

A. It allows approximate comparison of floating-point values with configurable tolerances.  
B. It is useful when exact binary floating-point equality is not appropriate.  
C. It automatically retries a flaky test until the values match.  
D. It can be used to compare sequences or mappings containing numeric values approximately.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** approx supports relative and absolute tolerances to account for floating-point representation and calculation differences.
- **B — Correct.** Decimal fractions often cannot be represented exactly in binary floating point, so approximate comparison is often appropriate.
- **C — Incorrect.** approx is an assertion helper, not a retry mechanism.
- **D — Correct.** pytest supports approximate comparison for common containers such as sequences and mappings of numeric values.

**Hint:** Focus on tolerance-based equality rather than test execution behavior.

### 7. Git workflow: annotated tags (True / False)

An annotated Git tag stores tag metadata such as the tagger, date, message, and optionally a signature; a lightweight tag is essentially a reference to a commit.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Annotated tags are full Git objects containing metadata; lightweight tags are simple references.
- **B — Incorrect.** The distinction described is the standard difference between annotated and lightweight tags.

**Hint:** Consider whether the tag itself is a Git object with metadata or just a reference.

### 8. Big O: repeated removal from the front of a Python list (Single-select)

What is the time complexity of removing the first element from a Python list using `pop(0)`, and what is the total cost of doing this n times on a list of n elements?

A. O(1) per operation and O(n) total  
B. O(n) per operation and O(n²) total  
C. O(log n) per operation and O(n log n) total  
D. O(n) per operation and O(n log n) total

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Removing the first item requires shifting the remaining elements left.
- **B — Correct.** A single pop(0) is O(n); repeating it n times yields a sum proportional to n + (n-1) + ... + 1, which is O(n²).
- **C — Incorrect.** Python lists are dynamic arrays, not linked lists or heaps; front removal is not logarithmic.
- **D — Incorrect.** The repeated shifts form a quadratic sum, not n log n.

**Hint:** After each front removal, the remaining elements must shift to fill the gap.

### 9. Two Sum: one-pass hash map (Multi-select)

For a standard one-pass Two Sum implementation, which statements are correct? Select all that apply.

A. For each current value x, look for target - x among previously seen values before storing the current value.  
B. A dictionary can map each previously seen value to its original index.  
C. The algorithm must sort the input before processing it.  
D. With average-case O(1) dictionary lookup, the expected time complexity is O(n).

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Looking up the complement first prevents using the same input position twice.
- **B — Correct.** Storing original indices allows the function to return positions from the input.
- **C — Incorrect.** The one-pass hash-map solution does not require sorting.
- **D — Correct.** Each element is processed once with expected constant-time dictionary operations, giving expected O(n) time.

**Hint:** Trace what the dictionary stores and when the current item is inserted.

### 10. Debugging: warnings versus exceptions (True / False)

A Python warning normally signals a noteworthy condition without automatically stopping execution, while an uncaught exception interrupts normal control flow.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Warnings are generally reported and execution continues; an uncaught exception propagates and interrupts the current flow.
- **B — Incorrect.** Warnings and exceptions have different default effects on program execution, even though warning filters can change warning handling.

**Hint:** Compare the default runtime behavior of warnings.warn() and raising an exception.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | Generator expression evaluation timing |
| 2 | B | __new__ versus __init__ |
| 3 | B | functools.partial |
| 4 | A | Vector indexing protocol |
| 5 | B | pytest.warns |
| 6 | A, B, D | pytest.approx |
| 7 | True | Annotated Git tags |
| 8 | B | List front-removal complexity |
| 9 | A, B, D | One-pass Two Sum |
| 10 | True | Warnings versus exceptions |

## Completion checklist

- [ ] I can reason about when closures created in generator expressions are invoked.
- [ ] I understand the difference between object creation and initialization.
- [ ] I can use functools.partial to preconfigure a callable.
- [ ] I can implement Vector indexing and slicing with __getitem__.
- [ ] I can assert expected warnings with pytest.warns.
- [ ] I can compare floating-point results using pytest.approx.
- [ ] I know the difference between annotated and lightweight Git tags.
- [ ] I can derive the quadratic cost of repeated list.pop(0).
- [ ] I can explain the one-pass hash-map Two Sum algorithm.
- [ ] I can distinguish warnings from uncaught exceptions.
