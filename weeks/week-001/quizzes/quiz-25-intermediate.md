# Python Week 001 — Quiz 25 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python typing: TypeGuard for narrowing types (Single-select)

A function checks whether a value is a list of strings and wants a static type checker to narrow the type after the check. Which return annotation is designed for this purpose?

A. `typing.Final[list[str]]`  
B. `typing.TypeGuard[list[str]]`  
C. `typing.ClassVar[list[str]]`  
D. `typing.NoReturn`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Final marks a name as not intended to be reassigned; it does not describe a runtime predicate that narrows a type.
- **B — Correct.** TypeGuard[T] marks a user-defined predicate whose true result tells a type checker that the value can be treated as T.
- **C — Incorrect.** ClassVar identifies class-level attributes in type annotations.
- **D — Incorrect.** NoReturn describes a function that does not return normally.

**Hint:** The annotation is intended for functions that return True or False after validating a value's type.

### 2. Python imports: controlling wildcard exports with __all__ (Single-select)

A module defines several helper names but wants `from module_name import *` to export only `parse` and `serialize`. What should it define?

A. `__all__ = ["parse", "serialize"]`  
B. `__private__ = ["parse", "serialize"]`  
C. `__exports__ = ("parse", "serialize")`  
D. `__name__ = ["parse", "serialize"]`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** When present, __all__ specifies the names imported by a wildcard import.
- **B — Incorrect.** __private__ is not the standard wildcard-export control.
- **C — Incorrect.** __exports__ is not the standard module protocol used by Python import *.
- **D — Incorrect.** __name__ identifies the module; it is not an export list.

**Hint:** Python modules use a conventional dunder variable named all.

### 3. Python iterators: consuming an iterator with itertools.tee (Single-select)

What is an important consequence of calling `itertools.tee(source, 2)` to create two independent iterators?

A. Both iterators share one cursor, so advancing either advances the other.  
B. The implementation may need to buffer values consumed by one iterator until the other catches up.  
C. The source is always converted eagerly into a tuple.  
D. The resulting iterators can be advanced only in alternating order.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** tee provides separate logical iteration positions.
- **B — Correct.** When one tee iterator advances ahead of the other, values must be retained in an internal buffer for the slower iterator, potentially using substantial memory.
- **C — Incorrect.** tee does not necessarily materialize the entire input eagerly.
- **D — Incorrect.** The iterators do not have to be advanced alternately.

**Hint:** Consider what must happen to an item already consumed by one branch but not yet requested by the other.

### 4. Vector class: reflected matrix multiplication (Single-select)

A Vector class supports the expression `vector @ matrix_like` through `__matmul__`. To support the reversed operand order `matrix_like @ vector` when the left operand does not handle the operation, which special method can Vector implement?

A. `__imatmul__`  
B. `__rmatmul__`  
C. `__matmul_reverse__`  
D. `__mul__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __imatmul__ supports in-place matrix multiplication with the @= operator.
- **B — Correct.** __rmatmul__ is the reflected-operation hook for the right operand when evaluating @.
- **C — Incorrect.** This is not a Python data-model special method.
- **D — Incorrect.** __mul__ implements the * operator, not @.

**Hint:** Compare the reflected method naming pattern with __radd__ and __rmul__.

### 5. pytest: enforcing a timeout on a test (Single-select)

A test suite uses the pytest-timeout plugin and wants a particular test to fail if it runs longer than two seconds. Which marker is commonly used by that plugin?

A. `@pytest.mark.timeout(2)`  
B. `@pytest.mark.duration(2)`  
C. `@pytest.mark.deadline(2)`  
D. `@pytest.mark.slow(2)`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** pytest-timeout provides the timeout marker to set a per-test timeout, subject to the plugin's configured method and environment.
- **B — Incorrect.** duration is not the standard pytest-timeout marker.
- **C — Incorrect.** deadline is not the marker provided by pytest-timeout.
- **D — Incorrect.** slow is not the timeout marker; projects may define their own marker with that name.

**Hint:** The plugin's marker uses the same word as the plugin's purpose.

### 6. pytest: controlling warnings in the test suite (Multi-select)

Which statements about pytest warning handling are correct? Select all that apply.

A. `filterwarnings` can be used as a pytest mark to configure warning filters for a test.  
B. The `-W` command-line option can configure Python warning filters for a pytest run.  
C. Every warning is always converted into an exception by pytest, regardless of configuration.  
D. A test can use `pytest.warns(...)` to assert that a particular warning is emitted.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** pytest.mark.filterwarnings allows warning-filter configuration at test or module level.
- **B — Correct.** pytest supports -W to pass warning-filter options for the test run.
- **C — Incorrect.** Warning handling depends on pytest and Python warning-filter configuration; warnings are not unconditionally exceptions.
- **D — Correct.** pytest.warns is a context manager for asserting that a warning of the expected category is emitted.

**Hint:** Separate configuring warning policy from asserting that one specific warning occurs.

### 7. Git: verifying a commit's signature (True / False)

The command `git verify-commit COMMIT` can verify the cryptographic signature associated with a signed commit, when the relevant verification setup and public key are available.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** git verify-commit checks a commit's GPG signature using the configured verification environment.
- **B — Incorrect.** Signature verification is the command's purpose; it is not limited to checking commit messages or file contents.

**Hint:** Compare verifying a signed commit with verifying a signed tag.

### 8. Big O: union of two hash sets (Single-select)

Two Python sets contain n and m elements. What is the expected time complexity of computing their union with `a | b`, assuming well-distributed hashes and ordinary average-case behavior?

A. O(1)  
B. O(min(n, m))  
C. O(n + m)  
D. O(n × m)

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** The result must account for the elements from both input sets.
- **B — Incorrect.** The operation cannot generally be bounded by only the smaller set's size because it must include elements from the larger set too.
- **C — Correct.** Constructing the union requires processing elements from both sets; expected hash-table membership and insertion costs are O(1) per element, giving O(n + m).
- **D — Incorrect.** A nested comparison of every element against every other element is unnecessary with hash sets.

**Hint:** Estimate the number of elements that must be visited across both inputs.

### 9. Two Sum: streaming input with a bounded memory budget (Multi-select)

A stream of integers must be checked for whether any two distinct earlier/current elements sum to a target. The stream cannot be rewound, and the implementation should stop as soon as it finds a pair. Which statements are correct? Select all that apply.

A. A one-pass hash set of previously seen values can detect a pair in expected O(n) time.  
B. The current value should be inserted into the set before checking its complement, otherwise a value cannot pair with itself when target is twice that value.  
C. Checking the complement before inserting the current value prevents using the same stream element twice.  
D. In the worst case, storing all distinct values seen so far requires O(n) additional space.

**Correct answers: A, C, D**

**Option explanations:**
- **A — Correct.** For each value x, checking whether target - x is already in the set gives expected constant-time lookup per item and expected O(n) total time.
- **B — Incorrect.** Inserting first could let the current item match itself when target equals 2*x, even though the contract requires distinct elements.
- **C — Correct.** Looking up first and inserting afterward ensures a match comes from a prior stream position.
- **D — Correct.** If all n streamed values are distinct and no pair is found, the set may retain all of them.

**Hint:** Preserve the order of lookup and insertion, and think about the maximum number of distinct values retained.

### 10. Debugging: Python's faulthandler and all-thread tracebacks (True / False)

The `faulthandler.dump_traceback(all_threads=True)` call can request traceback dumps for all Python threads, rather than only the current thread.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** dump_traceback supports the all_threads argument, which requests tracebacks for all threads when enabled and supported by the runtime.
- **B — Incorrect.** The all_threads option is specifically provided for this diagnostic use case.

**Hint:** Consider debugging a process where a thread is blocked and the current thread's stack is not enough.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | typing.TypeGuard |
| 2 | A | Module __all__ |
| 3 | B | itertools.tee buffering |
| 4 | B | Vector __rmatmul__ |
| 5 | A | pytest-timeout marker |
| 6 | A, B, D | pytest warning filters |
| 7 | True | git verify-commit |
| 8 | C | Set union complexity |
| 9 | A, C, D | Streaming Two Sum |
| 10 | True | faulthandler all_threads |

## Completion checklist

- [ ] I can use TypeGuard to narrow a type after a predicate check.
- [ ] I know how __all__ controls wildcard imports.
- [ ] I understand why itertools.tee may consume additional memory.
- [ ] I can implement reflected @ behavior with __rmatmul__.
- [ ] I know how pytest-timeout sets a per-test timeout.
- [ ] I can configure and assert warning behavior in pytest.
- [ ] I can verify a signed Git commit.
- [ ] I can derive expected O(n + m) complexity for set union.
- [ ] I can implement one-pass Two Sum for a non-rewindable stream.
- [ ] I can request traceback dumps for all Python threads.
