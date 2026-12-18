# Python Week 001 — Quiz 24 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python exceptions: handling ExceptionGroup with except* (Single-select)

In Python 3.11+, what is the purpose of an `except*` clause?

A. It catches only exceptions raised by generator functions.  
B. It handles matching members of an ExceptionGroup, allowing different exception types in the group to be handled separately.  
C. It catches every exception and suppresses it automatically.  
D. It is a shorthand for catching BaseException.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Generator functions do not define the purpose of except*.
- **B — Correct.** except* is designed for exception groups. Matching exceptions are handled as a subgroup, while unmatched exceptions can continue propagating.
- **C — Incorrect.** Exceptions are not automatically suppressed; the handler must handle them, and unhandled members may still propagate.
- **D — Incorrect.** It is not a general replacement for except BaseException.

**Hint:** Think about one task group producing several exceptions that need different handlers.

### 2. Python context management: dynamic resource stacks (Single-select)

A function opens a variable number of files based on runtime input. The number of files is not known when the function is written. Which standard-library tool is especially suitable for managing all of these context managers and ensuring they are closed on exit?

A. `contextlib.ExitStack`  
B. `contextlib.nullcontext` only  
C. `itertools.chain`  
D. `functools.reduce`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** ExitStack lets code enter context managers dynamically and unwinds them in reverse order when the stack exits, including during exception handling.
- **B — Incorrect.** nullcontext provides a no-op context manager; it does not manage a dynamic collection of resources.
- **C — Incorrect.** chain combines iterables and has no resource-lifecycle behavior.
- **D — Incorrect.** reduce combines values using a function; it does not manage context-manager cleanup.

**Hint:** Look for a context manager designed to enter other context managers programmatically.

### 3. Python dictionaries: the __missing__ hook (Single-select)

A subclass of dict defines `__missing__(self, key)`. When is this method called by the built-in dictionary lookup protocol?

A. Whenever an existing key is read.  
B. When a key is absent and it is accessed using subscription syntax, such as `mapping[key]`.  
C. Whenever a key is inserted with assignment syntax.  
D. When `mapping.get(key)` is called for a missing key.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Existing keys are found through the normal lookup path, so __missing__ is not called.
- **B — Correct.** A dict subclass can customize missing-key behavior through __missing__, which is invoked for a missing key during subscription lookup.
- **C — Incorrect.** Assignment uses the mapping's mutation behavior, not the missing-key lookup hook.
- **D — Incorrect.** dict.get does not invoke __missing__; it returns its default when the key is absent.

**Hint:** Compare square-bracket lookup with the get method.

### 4. Vector class: custom formatting (Single-select)

A Vector should support format specifications such as `format(vector, ".2f")` and `f"{vector:.2f}"`. Which special method should define this behavior?

A. `__repr__`  
B. `__format__`  
C. `__str__`  
D. `__bytes__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __repr__ provides the developer-oriented representation and is not the protocol for interpreting a format specification.
- **B — Correct.** __format__ receives the format specification string and controls how the object is formatted by format() and formatted string literals.
- **C — Incorrect.** __str__ provides a general human-readable string but does not receive the format specification.
- **D — Incorrect.** __bytes__ supports conversion to a bytes representation.

**Hint:** The special method name corresponds directly to the built-in format() function.

### 5. pytest: generating parameters during collection (Single-select)

A project needs to generate test parameters dynamically during collection, based on configuration or command-line options. Which pytest hook is designed for this purpose?

A. `pytest_generate_tests`  
B. `pytest_runtest_teardown`  
C. `pytest_sessionfinish`  
D. `pytest_assertrepr_compare`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** pytest_generate_tests can call metafunc.parametrize during collection to add parameter sets dynamically.
- **B — Incorrect.** This hook runs during teardown after a test has executed.
- **C — Incorrect.** This hook runs near the end of the test session.
- **D — Incorrect.** This hook customizes assertion comparison representations; it does not generate test cases.

**Hint:** The hook name refers to generating tests, and its metafunc argument exposes parametrization.

### 6. pytest: rerunning previously failing tests (Multi-select)

Which statements about pytest's `--lf` and `--ff` options are correct? Select all that apply.

A. `--lf` runs tests that failed in the previous test session, based on pytest's cache data.  
B. `--ff` runs previously failing tests first, then runs the remaining tests.  
C. Both options permanently delete passing tests from the test suite.  
D. These options can be useful when iterating on a bug fix, but they do not replace a full test run before delivery.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** --lf means last-failed and selects tests recorded as failing in the cache.
- **B — Correct.** --ff means failed-first: previously failing tests are prioritized, and the other tests are still run afterward.
- **C — Incorrect.** These options affect test selection and ordering for a run; they do not remove tests from the suite.
- **D — Correct.** They shorten feedback loops, but a full run is still important to detect regressions elsewhere.

**Hint:** Distinguish running only last failures from putting failures at the front of the run.

### 7. Git: moving a sequence of commits onto another base (True / False)

The command `git rebase --onto NEW_BASE OLD_BASE BRANCH` can replay the commits reachable from BRANCH but not from OLD_BASE onto NEW_BASE.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** --onto explicitly separates the new base from the upstream boundary used to determine which commits are replayed.
- **B — Incorrect.** The command is specifically designed for this kind of selective rebase operation.

**Hint:** Identify the three roles: destination base, old boundary, and branch being rewritten.

### 8. Big O: building a heap efficiently (Single-select)

Given an ordinary Python list of n values, what is the time complexity of calling `heapq.heapify(values)` to transform the list into a heap in place?

A. O(1)  
B. O(log n)  
C. O(n)  
D. O(n log n)

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** The operation must establish the heap invariant across the input elements.
- **B — Incorrect.** O(log n) describes the height-related cost of an individual heap push or pop, not heapifying an entire list.
- **C — Correct.** Bottom-up heap construction is O(n), which is more efficient than inserting all n elements one by one with heappush, which is O(n log n).
- **D — Incorrect.** This is the bound for repeated insertion, not the optimal bottom-up heapify operation.

**Hint:** Compare bottom-up construction with inserting each element separately.

### 9. Two Sum: counting index pairs (Multi-select)

An API receives a list of integers and a target. It must return the number of distinct index pairs `(i, j)` such that `i < j` and `nums[i] + nums[j] == target`. Every pair of indices counts separately, even if the values are equal. Which statements are correct? Select all that apply.

A. For `nums = [3, 3, 3]` and target `6`, the answer is 3.  
B. For `nums = [3, 3, 3]` and target `6`, the answer is 1 because all values are equal.  
C. A one-pass frequency-map approach can count pairs by adding the number of previously seen complements before incrementing the current value's frequency.  
D. A correct implementation may count the same pair twice by processing both `(i, j)` and `(j, i)`.

**Correct answers: A, C**

**Option explanations:**
- **A — Correct.** The three valid index pairs are (0, 1), (0, 2), and (1, 2).
- **B — Incorrect.** The contract counts index pairs, not unique value combinations.
- **C — Correct.** At each position, the frequency of target minus the current value equals the number of earlier indices that form valid pairs with it. Updating afterward prevents pairing an element with itself.
- **D — Incorrect.** Requiring the complement to come from previously seen elements counts each valid pair once, not in both orders.

**Hint:** Enumerate the indices, not just the distinct values.

### 10. Debugging: inspecting an exception after it has been raised (True / False)

Python's `pdb.post_mortem()` can start a debugger using the traceback from an exception that has already occurred, allowing inspection of the failing stack frames.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** post_mortem accepts a traceback (or uses the current exception traceback when available) and opens the debugger at the point of failure.
- **B — Incorrect.** This is precisely one of the intended uses of pdb.post_mortem.

**Hint:** Compare setting a breakpoint before execution with entering the debugger after an exception.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | ExceptionGroup and except* |
| 2 | A | contextlib.ExitStack |
| 3 | B | dict.__missing__ |
| 4 | B | Vector __format__ |
| 5 | A | pytest_generate_tests |
| 6 | A, B, D | pytest --lf and --ff |
| 7 | True | git rebase --onto |
| 8 | C | heapq.heapify complexity |
| 9 | A, C | Two Sum index-pair counting |
| 10 | True | pdb.post_mortem |

## Completion checklist

- [ ] I understand how except* handles members of an ExceptionGroup.
- [ ] I can use ExitStack to manage a dynamic number of context managers.
- [ ] I know when dict.__missing__ is called and how it differs from get().
- [ ] I can implement custom format specifications for a Vector.
- [ ] I know how pytest_generate_tests creates parameters during collection.
- [ ] I can distinguish pytest --lf from --ff.
- [ ] I understand the role of each argument in git rebase --onto.
- [ ] I can explain why heapify is O(n), not O(n log n).
- [ ] I can count distinct Two Sum index pairs when duplicate values exist.
- [ ] I know how pdb.post_mortem helps inspect an already-raised exception.
