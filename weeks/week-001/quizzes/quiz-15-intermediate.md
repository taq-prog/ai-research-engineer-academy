# Python Week 001 — Quiz 15 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python semantics: late binding in closures (Single-select)

What does this code print?

```python
callbacks = []
for value in range(3):
    callbacks.append(lambda: value)

print([callback() for callback in callbacks])
```

A. [0, 1, 2]  
B. [2, 2, 2]  
C. [0, 0, 0]  
D. It raises UnboundLocalError

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** The lambda does not capture a separate snapshot of value on each loop iteration.
- **B — Correct.** Closures resolve the free variable when called. By then the loop has completed and value is 2, so every callback returns 2.
- **C — Incorrect.** The variable is updated during the loop; it does not remain at its initial value.
- **D — Incorrect.** The variable exists in the enclosing scope and is bound when the callbacks are invoked.

**Hint:** Ask whether the lambda captures a value immediately or retains a reference to the enclosing variable.

### 2. OOP: cooperative multiple inheritance (Single-select)

In a cooperative multiple-inheritance hierarchy, why should each class implementation call `super()` rather than directly naming its parent class?

A. It always skips the current class in the MRO.  
B. It follows the method resolution order, allowing classes in the hierarchy to cooperate.  
C. It calls every parent method automatically, even if no parent uses super.  
D. It disables method overriding.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** super() does not mean "call my direct parent"; it delegates to the next implementation in the MRO.
- **B — Correct.** Cooperative calls let each class participate once in the method resolution order, provided the hierarchy is designed consistently.
- **C — Incorrect.** A class must itself delegate with super() for the chain to continue through it.
- **D — Incorrect.** super() works with overriding; it helps coordinate which implementation is called next.

**Hint:** Think of super() as "next in the MRO", not simply "my parent".

### 3. Python semantics: dictionary get default evaluation (Single-select)

What happens when this expression is evaluated?

```python
data = {"ready": True}
result = data.get("ready", expensive_fallback())
```

A. expensive_fallback() is called only if "ready" is absent.  
B. expensive_fallback() is evaluated before get() is called, even though its result is not selected.  
C. Python raises KeyError because get() requires an existing key.  
D. The fallback expression is stored and evaluated lazily later.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** dict.get() does not defer evaluation of the argument expression supplied as its default.
- **B — Correct.** Python evaluates function arguments before calling the function. The fallback call therefore happens before dict.get() executes.
- **C — Incorrect.** get() returns the default for a missing key rather than raising KeyError.
- **D — Incorrect.** The default is an ordinary already-evaluated object, not a lazy callback.

**Hint:** Separate Python's argument evaluation order from the behavior of dict.get() itself.

### 4. Vector class: iteration protocol (Single-select)

A Vector stores its components in a private tuple named _components. Which minimal method makes instances iterable in the same order as that tuple?

A. __next__ returning the tuple  
B. __iter__ returning iter(self._components)  
C. __getitem__ returning len(self._components)  
D. __contains__ returning self._components

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __next__ belongs to the iterator protocol; implementing it alone does not make the Vector return a fresh iterator.
- **B — Correct.** Returning an iterator over the tuple allows for loops and other iterable consumers to traverse the components.
- **C — Incorrect.** __getitem__ should retrieve an item by index or slice, not return the collection length.
- **D — Incorrect.** __contains__ implements membership checks, not iteration.

**Hint:** An iterable's __iter__ method should return an iterator object.

### 5. pytest: marking expected failures (Single-select)

A test is known to fail because a bug has not yet been fixed. The team wants pytest to report it as an expected failure, but also wants the test suite to fail if the test unexpectedly starts passing. Which marker configuration fits?

A. pytest.mark.skip  
B. pytest.mark.xfail(strict=True)  
C. pytest.mark.parametrize(strict=True)  
D. pytest.mark.filterwarnings("ignore")

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** skip prevents the test from running and cannot detect an unexpected pass.
- **B — Correct.** xfail marks the expected failure; strict=True turns an unexpected pass into a test-suite failure.
- **C — Incorrect.** parametrize supplies multiple test cases and has no strict option for expected failures.
- **D — Incorrect.** filterwarnings controls warning handling, not expected test outcomes.

**Hint:** Find the marker whose strict mode treats XPASS as a failure.

### 6. pytest: fixture finalization order (Multi-select)

Fixture A depends on fixture B. Both fixtures use yield to perform teardown after the test. Which statements are correct? Select all that apply.

A. B is set up before A because A depends on it.  
B. A is torn down before B.  
C. B is torn down before A.  
D. Pytest uses the fixture dependency relationship to determine setup and teardown order.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Dependencies must be available before the dependent fixture is set up.
- **B — Correct.** Teardown proceeds in reverse dependency order: the dependent A is finalized before its dependency B.
- **C — Incorrect.** This reverses the required teardown order and could destroy a resource while A still needs it.
- **D — Correct.** Fixture dependencies define ordering; pytest does not rely on the textual order in which fixtures happen to be declared.

**Hint:** Resources are acquired from dependencies outward and released in reverse order.

### 7. Git workflow: cherry-pick (True / False)

Running `git cherry-pick <commit>` applies the changes introduced by the specified commit onto the current branch by creating a new commit, rather than moving the current branch pointer to the original commit.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Cherry-pick replays the selected commit's change on the current HEAD and normally creates a new commit with a different parent and commit ID.
- **B — Incorrect.** Moving a branch pointer to an existing commit is closer to what checkout or reset can do, not the normal cherry-pick behavior.

**Hint:** Distinguish replaying a change from moving a reference to an existing commit.

### 8. Big O: sorting followed by repeated membership checks (Single-select)

A program sorts a list of n values, then performs n membership checks using the expression `value in values` on that same Python list. What is the overall worst-case time complexity?

A. O(n)  
B. O(n log n)  
C. O(n²)  
D. O(log n)

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** This ignores the cost of the repeated linear membership scans.
- **B — Incorrect.** Sorting costs O(n log n), but n list membership checks can cost O(n²) in total.
- **C — Correct.** Sorting is O(n log n); each list membership check is O(n) in the worst case, and n such checks cost O(n²), which dominates.
- **D — Incorrect.** A sorted Python list does not automatically make the in operator use binary search.

**Hint:** Analyze sorting and the membership loop separately, then keep the dominant term.

### 9. Two Sum: duplicates and index correctness (Multi-select)

For input `[4, 4, 1]` and target `8`, a Two Sum implementation must return two distinct indices. Which statements are correct? Select all that apply.

A. The valid pair is indices 0 and 1.  
B. A one-pass hash-map implementation can find the pair if it checks for the complement before storing the current value.  
C. Returning [0, 0] is valid because both positions contain 4.  
D. A test should verify that the returned indices are distinct and that their values sum to the target.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** The two occurrences of 4 are at different positions and sum to 8.
- **B — Correct.** On the second 4, the map already contains the first occurrence; looking up the complement finds index 0 before storing index 1.
- **C — Incorrect.** An element cannot be used twice; both indices must refer to distinct occurrences.
- **D — Correct.** These assertions test both index validity and the mathematical requirement.

**Hint:** Equal values do not mean equal positions. Track occurrences, not just values.

### 10. Debugging: assert statements and optimization (True / False)

Python may remove assert statements when run with optimization enabled, so assert should not be used for validation that must always execute on untrusted input.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Assertions are intended for internal debugging checks and can be omitted under optimization; use explicit conditional checks and exceptions for required runtime validation.
- **B — Incorrect.** An assert is not guaranteed to execute in optimized mode, so it is unsuitable as the only enforcement of an input contract.

**Hint:** Consider what the Python interpreter does when optimization is enabled.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Closure late binding |
| 2 | B | Cooperative multiple inheritance |
| 3 | B | Eager evaluation of function arguments |
| 4 | B | Vector iteration protocol |
| 5 | B | pytest xfail strict |
| 6 | A, B, D | Fixture dependency and teardown |
| 7 | True | Git cherry-pick |
| 8 | C | Sorting plus repeated list membership |
| 9 | A, B, D | Two Sum duplicates |
| 10 | True | assert and optimized execution |

## Completion checklist

- [ ] I can explain late binding in closures and how to avoid it.
- [ ] I understand how super() cooperates with the method resolution order.
- [ ] I know that Python evaluates function arguments before the call.
- [ ] I can make a Vector iterable using the iterator protocol.
- [ ] I can use xfail(strict=True) to detect unexpected passes.
- [ ] I understand fixture setup and teardown dependency order.
- [ ] I can explain how cherry-pick differs from moving a branch pointer.
- [ ] I can combine sorting and repeated membership costs in Big O analysis.
- [ ] I can handle duplicate values without reusing the same Two Sum index.
- [ ] I know why assert is not input validation.
