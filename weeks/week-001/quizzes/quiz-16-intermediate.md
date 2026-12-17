# Python Week 001 — Quiz 16 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python generators: closing a generator (Single-select)

What happens when `close()` is called on a suspended generator?

```python
def values():
    try:
        yield 1
        yield 2
    finally:
        print("cleanup")

gen = values()
print(next(gen))
gen.close()
```

A. It prints `1`, then raises StopIteration without printing cleanup.  
B. It prints `1`, then `cleanup`; the generator is closed.  
C. It prints `1`, then `2`, then `cleanup`.  
D. It has no effect until the generator is exhausted.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Closing a generator injects GeneratorExit at its suspension point; the finally block still runs.
- **B — Correct.** The first next() prints 1. close() resumes generator finalization, executing finally, and leaves the generator closed.
- **C — Incorrect.** close() does not request the next yielded value; it terminates the suspended generator.
- **D — Incorrect.** close() actively finalizes a suspended generator; it does not wait for natural exhaustion.

**Hint:** Consider how a `finally` block behaves when a generator is explicitly finalized.

### 2. OOP: dataclass frozen instances (Single-select)

Consider this declaration:

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: int
    y: int
```

What happens when code executes `point.x = 10` on an instance?

A. The assignment succeeds because dataclass fields are always mutable.  
B. Python raises FrozenInstanceError.  
C. Python silently creates a new Point instance.  
D. The assignment changes the class attribute x for every instance.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** frozen=True prevents ordinary attribute assignment after initialization.
- **B — Correct.** Dataclasses raise dataclasses.FrozenInstanceError for attempts to assign to a frozen instance field.
- **C — Incorrect.** Assignment does not replace or recreate the object.
- **D — Incorrect.** The field is an instance field, and the assignment does not mutate a class-level attribute.

**Hint:** frozen=True provides shallow immutability for normal attribute assignment; identify the documented exception type.

### 3. Python context managers: exception suppression (Single-select)

A context manager implements the following method:

```python
def __exit__(self, exc_type, exc_value, traceback):
    return True
```

What does returning True mean when an exception occurred inside the with block?

A. The exception is suppressed and does not propagate beyond the with statement.  
B. The exception is re-raised after __exit__ returns.  
C. The exception is converted to a warning.  
D. The context manager retries the with block.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** A truthy return value from __exit__ tells Python that the exception has been handled and should be suppressed.
- **B — Incorrect.** Returning a falsey value, such as None or False, allows the exception to propagate.
- **C — Incorrect.** The context manager protocol does not automatically convert exceptions into warnings.
- **D — Incorrect.** The with statement does not retry its body based on __exit__'s return value.

**Hint:** The return value of __exit__ controls whether an exception escapes the with statement.

### 4. Vector class: absolute magnitude (Single-select)

A Vector stores numeric components in `self._components`. Which implementation gives `abs(vector)` its usual Euclidean magnitude?

A. `def __abs__(self): return sum(self._components)`  
B. `def __abs__(self): return sum(x * x for x in self._components) ** 0.5`  
C. `def __len__(self): return sum(x * x for x in self._components) ** 0.5`  
D. `def __bool__(self): return sum(self._components)`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Summing components is not the Euclidean norm; negative components can also cancel positive ones.
- **B — Correct.** The Euclidean magnitude is the square root of the sum of squared components.
- **C — Incorrect.** __len__ should return a non-negative integer representing the number of components, not a magnitude.
- **D — Incorrect.** __bool__ should return a Boolean truth value and does not implement abs().

**Hint:** Recall the formula for vector length: square each component, sum, then take the square root.

### 5. pytest: indirect parametrization (Single-select)

A test needs to pass parameter values to a fixture so the fixture can prepare a resource for each case. Which pytest feature is intended for this?

A. `@pytest.mark.parametrize("resource", values, indirect=True)`  
B. `@pytest.fixture(scope="indirect")`  
C. `@pytest.mark.xfail(indirect=True)`  
D. `@pytest.mark.usefixtures(values)`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** With indirect=True, each parameter is passed to the named fixture through request.param, allowing fixture-controlled setup.
- **B — Incorrect.** Fixture scope accepts lifecycle scopes such as function, class, module, package, and session; indirect is not a scope.
- **C — Incorrect.** xfail marks expected failures and does not route parameters through fixtures.
- **D — Incorrect.** usefixtures requests fixture use but does not provide per-case indirect parameter values.

**Hint:** Look for the parametrize option that tells pytest to treat the parameter as fixture input.

### 6. pytest: conftest.py and fixture visibility (Multi-select)

Which statements about pytest's `conftest.py` files are correct? Select all that apply.

A. A conftest.py can define fixtures that tests in its directory subtree can use.  
B. A conftest.py must be imported manually by every test module that uses its fixtures.  
C. Nested conftest.py files can provide fixtures with a more local scope of availability.  
D. A conftest.py is a good place for shared test configuration and fixtures.

**Correct answers: A, C, D**

**Option explanations:**
- **A — Correct.** Pytest discovers conftest.py files and makes their fixtures available to tests in the relevant directory tree.
- **B — Incorrect.** Pytest loads conftest.py automatically; tests generally should not import it as an ordinary module.
- **C — Correct.** A conftest.py in a nested directory can provide fixtures to tests below that directory.
- **D — Correct.** Shared fixtures and directory-level test configuration are common uses for conftest.py.

**Hint:** Think about pytest's directory-based fixture discovery rather than Python import statements.

### 7. Git workflow: continuing a conflicted rebase (True / False)

After resolving all conflicts during an interactive or ordinary rebase, staging the resolved files with `git add` is normally followed by `git rebase --continue` to proceed.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Once conflicts are resolved and the resolutions are staged, --continue tells Git to resume replaying the remaining commits.
- **B — Incorrect.** git commit is not normally the next step in a paused rebase; Git manages the replay sequence and expects rebase --continue.

**Hint:** Recall the command Git suggests after you resolve and stage rebase conflicts.

### 8. Big O: binary heap operations (Single-select)

For a binary min-heap containing n elements, what are the typical time complexities of reading the minimum element, inserting an element, and removing the minimum element, respectively?

A. O(log n), O(1), O(n)  
B. O(1), O(log n), O(log n)  
C. O(n), O(log n), O(1)  
D. O(1), O(n), O(n log n)

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** The root contains the minimum and can be read directly; insertion and removal require heap repair.
- **B — Correct.** The root lookup is O(1). Insert and remove-min restore the heap property by moving along a tree path of height O(log n).
- **C — Incorrect.** Finding the minimum in an unsorted array can be O(n), but a heap keeps it at the root.
- **D — Incorrect.** Heap insertion and removal do not require scanning or sorting the entire collection.

**Hint:** A binary heap is a complete binary tree, whose height grows logarithmically with its number of elements.

### 9. Two Sum: sorted two-pointer strategy (Multi-select)

You choose to solve Two Sum by sorting the input and using two pointers. The function contract requires returning indices from the original input. Which practices are correct? Select all that apply.

A. Store each value together with its original index before sorting.  
B. Return the positions in the sorted array as if they were original indices.  
C. Move the left pointer right when the current sum is too small, and the right pointer left when it is too large.  
D. Verify that the returned original indices are distinct and their input values sum to the target.

**Correct answers: A, C, D**

**Option explanations:**
- **A — Correct.** Pairing values with original indices preserves the mapping after sorting.
- **B — Incorrect.** Sorting changes positions; sorted-array positions may refer to different indices in the original input.
- **C — Correct.** For ascending values, increasing the left value raises the sum, while decreasing the right value lowers it.
- **D — Correct.** These checks validate both the algorithm's result and the public index contract.

**Hint:** The two-pointer logic works on sorted values, but the API may require original positions.

### 10. Debugging: conditional breakpoints (True / False)

A conditional breakpoint in a debugger pauses execution only when its specified condition evaluates to true.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Conditional breakpoints help inspect a specific state without stopping on every visit to the same line.
- **B — Incorrect.** A regular breakpoint pauses whenever execution reaches it; a conditional breakpoint adds a Boolean condition.

**Hint:** Compare a normal breakpoint with one configured to stop only for a particular loop value or state.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Generator close and finalization |
| 2 | B | Frozen dataclasses |
| 3 | A | Context-manager exception suppression |
| 4 | B | Vector Euclidean magnitude |
| 5 | A | pytest indirect parametrization |
| 6 | A, C, D | conftest.py fixture discovery |
| 7 | True | Git rebase continuation |
| 8 | B | Binary heap complexity |
| 9 | A, C, D | Two Sum with sorted two pointers |
| 10 | True | Conditional debugging breakpoints |

## Completion checklist

- [ ] I understand how generator.close() triggers finalization.
- [ ] I know what frozen=True guarantees for dataclass instances.
- [ ] I can explain how __exit__ suppresses an exception.
- [ ] I can implement the Euclidean magnitude of a Vector.
- [ ] I know when pytest indirect parametrization is useful.
- [ ] I understand fixture discovery through conftest.py.
- [ ] I can continue a rebase after resolving conflicts.
- [ ] I know the typical complexities of binary heap operations.
- [ ] I can preserve original indices when using sorted Two Sum.
- [ ] I can use conditional breakpoints to narrow down a bug.
