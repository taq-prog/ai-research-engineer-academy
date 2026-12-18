# Python Week 001 — Quiz 26 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python typing: ParamSpec for preserving callable signatures (Single-select)

A decorator accepts any callable and returns a wrapper that should preserve the original callable's parameter types and return type for static type checking. Which typing feature is designed to capture and forward a callable's parameter specification?

A. `typing.TypeVar` only  
B. `typing.ParamSpec`  
C. `typing.TypedDict`  
D. `typing.NewType`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** TypeVar represents a type variable, but by itself it does not capture an arbitrary callable's parameter list.
- **B — Correct.** ParamSpec captures a callable's parameter specification and can be forwarded through wrappers, often together with a return TypeVar.
- **C — Incorrect.** TypedDict describes dictionary shapes with a fixed set of keys and value types.
- **D — Incorrect.** NewType creates a distinct static type based on an existing type; it does not model callable signatures.

**Hint:** Think about a decorator that accepts arbitrary positional and keyword arguments but wants to preserve the wrapped function's signature.

### 2. Python imports: circular imports and partially initialized modules (Single-select)

Module `alpha` imports `beta`, while `beta` imports `alpha` during module initialization. Why can this produce an error saying that a name cannot be imported from a partially initialized module?

A. Python never caches imported modules.  
B. Python places a module in `sys.modules` before executing its body completely, so the other module may observe it before the requested name has been defined.  
C. Python automatically executes every module twice when a circular import occurs.  
D. Circular imports are always syntax errors.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Python does cache modules in sys.modules during import processing.
- **B — Correct.** The module object is registered before its body finishes executing. A circular import can therefore encounter the partially initialized module before a particular attribute has been created.
- **C — Incorrect.** Re-execution twice is not the general mechanism behind this error.
- **D — Incorrect.** Circular imports are not syntax errors; they can fail at runtime depending on import order and when names are accessed.

**Hint:** Consider what happens if a module is visible in the import cache before its top-level statements have all run.

### 3. Python async: cancellation and CancelledError (Single-select)

An asyncio task is cancelled while awaiting an operation. Which statement best describes cancellation?

A. Cancellation immediately kills the task at the operating-system level.  
B. Cancellation requests that `asyncio.CancelledError` be raised in the task at a cancellation point, allowing cleanup code to run.  
C. Cancellation silently returns None from the coroutine.  
D. A task can never catch or clean up after cancellation.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** asyncio cancellation is cooperative; it is not an operating-system thread kill.
- **B — Correct.** Task cancellation arranges for CancelledError to be thrown into the coroutine, usually at an await point. The coroutine can run finally blocks and cleanup before cancellation propagates.
- **C — Incorrect.** Cancellation is represented by an exception, not an automatic None return.
- **D — Incorrect.** Coroutines can use try/finally for cleanup and may catch CancelledError, though suppressing cancellation should be done deliberately.

**Hint:** Think of cancellation as an exception injected into coroutine execution, not as forcibly terminating a thread.

### 4. Vector class: in-place matrix multiplication (Single-select)

A Vector-like class wants to customize the behavior of the augmented assignment operator `@=`. Which special method is the corresponding in-place protocol hook?

A. `__rmatmul__`  
B. `__imatmul__`  
C. `__matmul__`  
D. `__iadd__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __rmatmul__ handles reflected @ operations when the object is on the right.
- **B — Correct.** __imatmul__ implements the in-place matrix multiplication operation used by @=.
- **C — Incorrect.** __matmul__ implements ordinary @, not specifically its in-place augmented-assignment form.
- **D — Incorrect.** __iadd__ corresponds to +=.

**Hint:** Match the operator @ with the in-place naming pattern used by methods such as __iadd__.

### 5. pytest: selecting tests by a custom marker expression (Single-select)

A project marks tests with `@pytest.mark.integration` and wants to run only tests carrying that marker. Which pytest command-line option is used to select tests by marker expression?

A. `-k integration`  
B. `-m integration`  
C. `--collect-only integration`  
D. `--ignore=integration`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** -k selects tests by matching keywords or names, not specifically by marker expression.
- **B — Correct.** -m evaluates a marker expression and selects tests whose markers match it.
- **C — Incorrect.** --collect-only displays collected tests without running them; it does not take a marker expression as this selector.
- **D — Incorrect.** --ignore excludes a filesystem path, not tests by marker.

**Hint:** The command-line option uses the same initial letter as the word marker.

### 6. pytest: fixture finalizers and teardown (Multi-select)

Which statements about pytest fixture cleanup are correct? Select all that apply.

A. Code after a fixture's `yield` runs during teardown if setup reached the yield statement.  
B. A fixture can register a cleanup callback with `request.addfinalizer`.  
C. If fixture setup raises before reaching `yield`, code after that yield is still guaranteed to run.  
D. When fixtures depend on other fixtures, teardown generally follows the reverse order of setup/dependency resolution.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** pytest resumes the generator fixture after the yield to execute its teardown code.
- **B — Correct.** addfinalizer registers a callable for cleanup when the fixture is torn down.
- **C — Incorrect.** If setup fails before the yield, the generator has not reached the point where pytest can resume it for post-yield teardown. Already-established dependent fixtures are still finalized.
- **D — Correct.** Dependent fixtures are torn down in reverse dependency order so resources are released safely.

**Hint:** Distinguish cleanup registered before a failure from code located after a yield that was never reached.

### 7. Git: identifying the commit that introduced a line (True / False)

The command `git blame -L 20,30 -- path/to/file.py` can show the commit and author information associated with lines 20 through 30 of the specified file.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** git blame attributes lines to the commits that last modified them, and -L limits the displayed range.
- **B — Incorrect.** Line-range selection is a supported use of git blame.

**Hint:** The -L option accepts a line range and narrows the blame output.

### 8. Big O: sorting a list with Timsort (Single-select)

What is the worst-case time complexity of Python's built-in list sorting operation, `list.sort()`, for n elements?

A. O(1)  
B. O(log n)  
C. O(n log n)  
D. O(n²) in every case

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** Sorting requires examining and arranging the input elements.
- **B — Incorrect.** O(log n) is too small for sorting an arbitrary collection.
- **C — Correct.** Python's Timsort has O(n log n) worst-case time complexity, while it can perform close to O(n) on data with existing ordered runs.
- **D — Incorrect.** Timsort is not quadratic in every case; its worst-case bound is O(n log n).

**Hint:** Remember the standard comparison-sorting lower bound and that Timsort can exploit already ordered runs.

### 9. Two Sum: counting pairs with a frequency map (Multi-select)

An API must count all index pairs `(i, j)` where `i < j` and `nums[i] + nums[j] == target`. Which statements about a one-pass frequency-map solution are correct? Select all that apply.

A. For each current value x, add the current frequency of `target - x` to the answer before incrementing the frequency of x.  
B. The algorithm can count multiple index pairs that share the same value, because the map stores occurrence counts.  
C. The frequency map must store only one occurrence per distinct value; duplicate counts are irrelevant.  
D. The algorithm uses O(n) additional space in the worst case.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** The map represents earlier positions only. Adding the complement frequency counts all valid pairs ending at the current index without pairing the current element with itself.
- **B — Correct.** If a complement has appeared several times, each earlier occurrence forms a distinct index pair with the current element.
- **C — Incorrect.** A set of distinct values would lose the multiplicity needed to count all index pairs.
- **D — Correct.** In the worst case, the map can contain up to n distinct values.

**Hint:** The count represents how many earlier indices can pair with the current index, not merely whether a complement exists.

### 10. Debugging: Python's sys.settrace (True / False)

Python's `sys.settrace()` can install a tracing function that receives events such as function calls, line execution, returns and exceptions for the current thread.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** sys.settrace installs a per-thread trace function that can observe call, line, return and exception events; tracing can add significant runtime overhead.
- **B — Incorrect.** These are the standard trace events exposed by Python's tracing mechanism.

**Hint:** Think of the low-level mechanism that debuggers and coverage tools can build on.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | typing.ParamSpec |
| 2 | B | Circular imports |
| 3 | B | asyncio task cancellation |
| 4 | B | Vector __imatmul__ |
| 5 | B | pytest -m |
| 6 | A, B, D | Fixture finalization |
| 7 | True | git blame -L |
| 8 | C | Timsort complexity |
| 9 | A, B, D | Two Sum pair counting |
| 10 | True | sys.settrace |

## Completion checklist

- [ ] I can use ParamSpec to preserve callable parameter types in decorators.
- [ ] I understand why circular imports can expose partially initialized modules.
- [ ] I know how asyncio task cancellation is delivered and cleaned up.
- [ ] I can implement the @= protocol with __imatmul__.
- [ ] I can select pytest tests by marker expression with -m.
- [ ] I understand yield teardown, addfinalizer and fixture cleanup order.
- [ ] I can use git blame with a line range.
- [ ] I know the worst-case complexity of Python's list sorting.
- [ ] I can count all Two Sum index pairs using occurrence frequencies.
- [ ] I know what events sys.settrace can observe.
