# Python Week 001 — Quiz 23 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python functions: functools.singledispatch (Single-select)

A function is decorated with `@functools.singledispatch`, and implementations are registered for `int` and `str`. Which argument determines which registered implementation is selected?

A. The return type of the function.  
B. The type of the first positional argument.  
C. The type of every positional argument combined.  
D. The name of the calling function.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Dispatch happens before the implementation runs, so the return type is not available for selecting the implementation.
- **B — Correct.** singledispatch selects an implementation based on the type of the first argument.
- **C — Incorrect.** Dispatch is based on the first argument only; generic dispatch across multiple arguments is not what singledispatch provides.
- **D — Incorrect.** The caller's name does not participate in dispatch.

**Hint:** The decorator's name contains "single" for a reason: focus on one argument.

### 2. Python collections: Counter.subtract (Single-select)

What is the key difference between `Counter.subtract(other)` and `counter - other`?

A. subtract mutates the Counter and can retain zero or negative counts; the binary subtraction operator returns a new Counter containing only positive results.  
B. subtract always returns a new Counter, while the binary operator mutates the original.  
C. Both operations mutate the original Counter and remove negative counts.  
D. subtract can only be used when both Counters have identical keys.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Counter.subtract updates the current object and allows counts to become zero or negative. Counter subtraction creates a new Counter and discards non-positive results.
- **B — Incorrect.** This reverses the mutation behavior of the method and operator.
- **C — Incorrect.** The two operations differ in mutation and in how non-positive counts are handled.
- **D — Incorrect.** Counters can be subtracted even when their key sets differ; missing counts are treated as zero.

**Hint:** Check both whether the original object changes and what happens to negative counts.

### 3. Python runtime: shallow immutability of frozen dataclasses (Single-select)

Consider this code:

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    tags: list[str]

config = Settings(tags=["stable"])
config.tags.append("beta")
```

What happens when the final line executes?

A. It raises FrozenInstanceError because every object reachable from a frozen dataclass is immutable.  
B. It succeeds and mutates the list stored in the frozen instance.  
C. It creates a new Settings instance automatically.  
D. It raises TypeError because lists cannot be fields of frozen dataclasses.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** frozen prevents normal reassignment of dataclass attributes; it does not recursively freeze mutable objects referenced by those attributes.
- **B — Correct.** The tags attribute still refers to a mutable list, and calling append mutates that list without assigning a new value to config.tags.
- **C — Incorrect.** Mutating the list does not create or replace the Settings instance.
- **D — Incorrect.** A frozen dataclass can hold a list; the frozen guarantee is shallow rather than deep.

**Hint:** Distinguish rebinding an attribute from mutating the object that the attribute references.

### 4. Vector class: truth-value testing (Single-select)

A Vector should be considered false only when all its components are zero. Which special method is the direct protocol for defining its truth value in an expression such as `if vector:`?

A. `__len__` only, regardless of whether the Vector has nonzero components.  
B. `__bool__`  
C. `__contains__`  
D. `__index__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** If __bool__ is absent, Python may use __len__ as a fallback, but length normally describes the number of components, not whether all values are zero.
- **B — Correct.** __bool__ directly defines truth-value testing and should return True or False according to the Vector's chosen semantics.
- **C — Incorrect.** __contains__ defines membership testing with in.
- **D — Incorrect.** __index__ supports integer-index contexts such as slicing and certain built-ins.

**Hint:** The method name matches the built-in bool() conversion.

### 5. pytest: temporarily limiting monkeypatch lifetime (Single-select)

A test needs to patch two attributes only within a small section of the test, then restore them before the test continues. Which pytest feature is designed to create a nested patching scope?

A. `monkeypatch.context()`  
B. `pytest.fixture(scope="session")`  
C. `pytest.mark.parametrize()`  
D. `tmp_path_factory.mktemp()`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** monkeypatch.context() creates a context manager whose patches are undone when that context exits, allowing a shorter lifetime than the whole test.
- **B — Incorrect.** Fixture scope controls fixture caching and lifetime; it does not create a nested monkeypatch lifetime.
- **C — Incorrect.** parametrize creates multiple test cases from parameter sets.
- **D — Incorrect.** tmp_path_factory creates temporary directories, not scoped attribute patches.

**Hint:** Look for a context manager associated with the monkeypatch fixture.

### 6. pytest: parametrizing fixtures (Multi-select)

Which statements about a parametrized pytest fixture are correct? Select all that apply.

A. The fixture can declare a `params` sequence, causing pytest to run dependent tests for each parameter.  
B. The current parameter can be accessed through the `request.param` attribute inside the fixture.  
C. Every test using the fixture is guaranteed to run only once, regardless of the number of parameters.  
D. Fixture parametrization can be useful for running the same test logic against several implementations or configurations.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** A fixture's params argument tells pytest to create a test variation for each supplied parameter.
- **B — Correct.** The fixture can read the active parameter from request.param.
- **C — Incorrect.** Tests that depend on a parametrized fixture are normally executed for each parameter value.
- **D — Correct.** This is a common way to reuse one test suite across different backends, settings, or implementations.

**Hint:** Think of fixture parameters as inputs that generate separate test cases.

### 7. Git workflow: checking whitespace errors (True / False)

The command `git diff --check` can report whitespace errors such as trailing whitespace in the diff, without modifying the working tree.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** git diff --check checks the diff for whitespace problems and reports them; it does not edit the files.
- **B — Incorrect.** The command is a diagnostic check, not a formatting or cleanup operation.

**Hint:** The word "check" indicates validation rather than applying a fix.

### 8. Big O: dictionary insertion and amortized complexity (Single-select)

For a Python dictionary, what best describes the average amortized time complexity of inserting one new key-value pair?

A. O(n) for every insertion because the dictionary may resize.  
B. O(1) amortized, although an individual resize can take O(n).  
C. O(log n) amortized because dictionaries are balanced trees.  
D. O(n log n) because each insertion sorts the keys.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Some insertions trigger resizing, but not every insertion pays the full resizing cost.
- **B — Correct.** Dictionary insertion is expected O(1) amortized; occasional resizing can cost O(n), spread across many operations.
- **C — Incorrect.** Python dictionaries are hash tables, not balanced search trees.
- **D — Incorrect.** Insertion does not sort dictionary keys.

**Hint:** Separate the cost of a typical insertion from the occasional resize operation.

### 9. Two Sum: sorted input and original indices (Multi-select)

A Two Sum API receives a sorted list of integers but must return the original indices in the caller's input, using zero-based indexing. Which approaches can preserve the correct index contract? Select all that apply.

A. Keep each value paired with its original index before sorting, then use the two-pointer scan on those pairs.  
B. Use two pointers on the sorted values and return their sorted positions as if they were original indices.  
C. If the input is guaranteed to already be sorted and is not copied or rearranged, the two-pointer positions are also the original indices.  
D. Return the values instead of indices without changing the documented API contract.

**Correct answers: A, C**

**Option explanations:**
- **A — Correct.** Carrying original indices alongside values preserves the mapping even if the implementation sorts or rearranges the pairs.
- **B — Incorrect.** Sorted positions do not necessarily correspond to original positions after sorting; returning them can violate the API contract.
- **C — Correct.** If the caller's input is already sorted and the algorithm scans it without rearranging it, the positions found by the two pointers are the original indices.
- **D — Incorrect.** Returning values changes the API's specified output type and meaning.

**Hint:** Ask whether the positions used by the algorithm still refer to the caller's original sequence.

### 10. Debugging: tracing Python memory allocations (True / False)

Python's `tracemalloc` module can trace memory allocations made by Python and help compare allocation snapshots to investigate where memory usage grows.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** tracemalloc records allocation tracebacks and supports snapshots that can be compared to identify sources of increased traced memory.
- **B — Incorrect.** The module is specifically provided for tracing and analyzing Python memory allocations; it is not a general profiler for every native allocation made by external libraries.

**Hint:** Think about allocation snapshots rather than CPU execution time.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | functools.singledispatch |
| 2 | A | Counter.subtract |
| 3 | B | Frozen dataclass and nested mutability |
| 4 | B | Vector __bool__ |
| 5 | A | monkeypatch.context |
| 6 | A, B, D | Parametrized fixtures |
| 7 | True | git diff --check |
| 8 | B | Dictionary amortized insertion |
| 9 | A, C | Two Sum original-index preservation |
| 10 | True | tracemalloc |

## Completion checklist

- [ ] I know that singledispatch selects an implementation using the first argument's type.
- [ ] I can distinguish Counter.subtract from Counter subtraction.
- [ ] I understand why frozen dataclasses do not recursively freeze nested mutable objects.
- [ ] I can define Vector truth-value behavior with __bool__.
- [ ] I can limit monkeypatch changes to a nested context.
- [ ] I can use request.param with parametrized fixtures.
- [ ] I can check diffs for whitespace errors with git diff --check.
- [ ] I understand amortized O(1) dictionary insertion and occasional resizing.
- [ ] I can preserve original indices in a Two Sum implementation.
- [ ] I know how tracemalloc snapshots help investigate memory growth.
