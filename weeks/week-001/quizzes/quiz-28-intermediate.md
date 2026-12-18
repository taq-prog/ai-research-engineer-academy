# Python Week 001 — Quiz 28 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python typing: Self for methods returning the concrete subclass (Single-select)

A base class defines a fluent method that mutates the object and returns `self`. Subclasses should inherit a precise return type without repeating their class names in annotations. Which typing feature is designed for this pattern?

A. `typing.Self`  
B. `typing.AnyStr`  
C. `typing.NoReturn`  
D. `typing.ClassVar`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Self represents the type of the current instance and supports methods whose return type follows the concrete subclass, such as fluent APIs.
- **B — Incorrect.** AnyStr is a legacy constrained type variable for str and bytes; it does not express the current class type.
- **C — Incorrect.** NoReturn describes a function that does not return normally.
- **D — Incorrect.** ClassVar marks class-level attributes and does not represent an instance's concrete subtype.

**Hint:** Look for the typing construct intended for methods like clone(), copy(), or fluent configuration methods that return the same concrete type.

### 2. Python object model: __class_getitem__ (Single-select)

A class wants to support subscription at the class level, such as `Container[int]`, by customizing the result of that expression. Which special method is intended for this?

A. `__getitem__`  
B. `__class_getitem__`  
C. `__getattr__`  
D. `__index__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __getitem__ handles subscription on instances, such as container[0].
- **B — Correct.** __class_getitem__ handles subscription on a class object and is commonly used to implement generic class syntax.
- **C — Incorrect.** __getattr__ handles fallback attribute lookup, not subscription syntax.
- **D — Incorrect.** __index__ provides an integer-like value for indexing contexts; it does not implement class subscription.

**Hint:** The expression uses the class itself on the left side of square brackets, not an instance.

### 3. Python concurrency: threading.Condition (Single-select)

A worker thread should wait until a shared predicate becomes true. The predicate is protected by a lock, and the worker must avoid missed notifications and spurious wakeups. Which pattern is the appropriate use of `threading.Condition`?

A. Call notify() repeatedly without acquiring the condition lock.  
B. Acquire the condition and use wait_for(predicate), while the notifying thread updates the state under the same condition and calls notify().  
C. Replace the condition with time.sleep() in a loop; this guarantees no missed state changes.  
D. Call wait() once and assume it can never return before notification.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Condition notification must be performed while holding the associated lock; otherwise the call raises a runtime error.
- **B — Correct.** wait_for repeatedly checks the predicate while managing the condition lock and waiting as needed. The notifying thread changes the shared state under the same condition and then notifies waiters.
- **C — Incorrect.** Polling with sleep can add latency and does not provide the synchronization guarantees of a condition variable.
- **D — Incorrect.** Waits may return spuriously; callers should always re-check the predicate.

**Hint:** Condition variables coordinate around a predicate. Notifications are hints to re-check state, not proof that the predicate is true.

### 4. Vector class: supporting the built-in divmod() (Single-select)

A numeric Vector type wants to define how `divmod(vector, scalar)` behaves. Which special method corresponds to the built-in `divmod()` operation?

A. `__floordivmod__`  
B. `__divmod__`  
C. `__mod__`  
D. `__truedivmod__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __floordivmod__ is not the data-model method used by divmod().
- **B — Correct.** __divmod__ implements divmod(a, b), typically returning a pair containing quotient and remainder.
- **C — Incorrect.** __mod__ implements the remainder operator % by itself.
- **D — Incorrect.** __truedivmod__ is not a standard special method.

**Hint:** The built-in function has a matching dunder method name.

### 5. pytest: inspecting captured logging records (Single-select)

A test needs to assert that a warning-level log record was emitted and inspect its logger name and message. Which pytest fixture is designed for capturing log records?

A. `capsys`  
B. `caplog`  
C. `monkeypatch`  
D. `recwarn`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** capsys captures writes to stdout and stderr.
- **B — Correct.** caplog captures logging records and exposes records and text for assertions, including attributes such as levelname, name, and message.
- **C — Incorrect.** monkeypatch changes attributes, environment variables, paths, and related state during a test.
- **D — Incorrect.** recwarn captures Python warnings, not logging records.

**Hint:** Distinguish the logging system from standard output and Python's warnings framework.

### 6. pytest: parametrization IDs and selecting a case (Multi-select)

A parametrized test uses explicit IDs for its cases:

```python
@pytest.mark.parametrize(
    "value",
    [1, 2, 3],
    ids=["small", "medium", "large"],
)
def test_scale(value):
    ...
```

Which statements are correct? Select all that apply.

A. The IDs help make test case node IDs readable.  
B. A specific case can be selected with `-k medium`.  
C. The IDs replace the parameter values, so value is the string "medium" for the second case.  
D. The IDs can make failure reports easier to understand.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Explicit IDs are incorporated into collected test node IDs, making parametrized cases easier to identify.
- **B — Correct.** -k selects tests by keyword expression and can match a parametrized case ID such as medium.
- **C — Incorrect.** IDs label test cases; they do not replace the actual parameter values passed to the test function.
- **D — Correct.** Descriptive IDs help identify which input case failed in reports and CI output.

**Hint:** Think of IDs as labels for collected test cases, not as transformed test data.

### 7. Git: checking out a file from another commit without moving HEAD (True / False)

The command `git restore --source=<commit> -- path/to/file.py` can restore that path's working-tree content from the specified commit without moving the current branch or HEAD.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** git restore can take content from a chosen source tree and update the working tree path. Without --staged, it does not move HEAD or change the current branch reference.
- **B — Incorrect.** Moving HEAD is associated with commands such as switch, checkout of a branch, or reset, not this restore operation.

**Hint:** Separate restoring a path's contents from changing the currently checked-out commit.

### 8. Big O: dictionary lookup with a custom hash function (True / False)

A Python dictionary lookup is always expected O(1), even if every key's `__hash__` method returns the same hash value.

A. True  
B. False

**Correct answer: B — False**

**Option explanations:**
- **A — Incorrect.** When many keys collide, the dictionary must perform additional equality checks while probing, so lookup can degrade substantially.
- **B — Correct.** Expected O(1) relies on reasonable hash distribution. Severe collisions can lead to O(n) lookup behavior in the worst case.

**Hint:** Hash tables need both hashing and equality checks. What happens when hashing stops distinguishing keys?

### 9. Two Sum: counting pairs when all values are equal (Multi-select)

An array contains n copies of the same integer x, and the target is `2 * x`. The API must count all pairs of distinct indices `(i, j)` where `i < j`. Which statements are correct? Select all that apply.

A. The number of valid pairs is `n * (n - 1) // 2`.  
B. A one-pass frequency map can accumulate the answer by adding the number of earlier x values before incrementing the count for the current x.  
C. The answer is n because each element can pair only with the next element.  
D. A set containing x is sufficient to recover the total number of index pairs.

**Correct answers: A, B**

**Option explanations:**
- **A — Correct.** Every choice of two distinct positions forms a valid pair, so the count is the binomial coefficient n choose 2.
- **B — Correct.** At position k, exactly k earlier occurrences can pair with the current occurrence. Summing 0 + 1 + ... + (n - 1) gives n(n - 1)/2.
- **C — Incorrect.** This counts only adjacent pairs, not all combinations of distinct indices.
- **D — Incorrect.** A set discards multiplicity and cannot determine how many index pairs exist.

**Hint:** Count how many earlier positions each new element can pair with.

### 10. Debugging: tracing memory allocations with tracemalloc (Single-select)

A Python application needs to compare snapshots and identify which source lines are responsible for the largest increases in traced Python memory allocations. Which approach is appropriate?

A. Use `tracemalloc.start()`, take snapshots with `tracemalloc.take_snapshot()`, then compare them with `Snapshot.compare_to()`.  
B. Use `sys.setrecursionlimit()` and inspect the return value.  
C. Use `gc.disable()` and assume it reports allocation locations.  
D. Use `time.process_time()` and compare CPU time between runs.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** tracemalloc records traced memory allocation traces. Comparing snapshots can show differences grouped by traceback or source location.
- **B — Incorrect.** The recursion limit controls the interpreter's recursion-depth limit; it does not profile memory allocations.
- **C — Incorrect.** Disabling cyclic garbage collection does not provide allocation snapshots or source-line statistics.
- **D — Incorrect.** process_time measures CPU time, not memory allocation locations.

**Hint:** Look for the standard-library module whose name combines tracing with memory allocations.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | typing.Self |
| 2 | B | __class_getitem__ |
| 3 | B | threading.Condition |
| 4 | B | Vector __divmod__ |
| 5 | B | pytest caplog |
| 6 | A, B, D | Parametrization IDs |
| 7 | True | git restore --source |
| 8 | False | Dictionary hash collisions |
| 9 | A, B | Two Sum duplicate-pair counting |
| 10 | A | tracemalloc snapshots |

## Completion checklist

- [ ] I can use typing.Self for methods that return the concrete instance type.
- [ ] I understand the purpose of __class_getitem__.
- [ ] I can use threading.Condition with a predicate and wait_for().
- [ ] I know which special method implements divmod().
- [ ] I can inspect logging records with pytest's caplog fixture.
- [ ] I understand how parametrization IDs affect test selection and reports.
- [ ] I can restore a file from another commit without moving HEAD.
- [ ] I understand why severe hash collisions can degrade dictionary lookup.
- [ ] I can count all Two Sum pairs when duplicate values occur.
- [ ] I can compare tracemalloc snapshots to investigate memory growth.
