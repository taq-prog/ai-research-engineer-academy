# Python Week 001 — Quiz 27 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python typing: Concatenate for decorators that inject an argument (Single-select)

A decorator injects a `RequestContext` as the first positional argument before calling the wrapped function. Which typing construct can describe a callable whose first parameter is prepended while preserving the remaining parameter specification?

A. `typing.Concatenate[RequestContext, P]`  
B. `typing.TypeGuard[RequestContext]`  
C. `typing.ClassVar[RequestContext]`  
D. `typing.Final[RequestContext]`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Concatenate is used with ParamSpec to describe adding or removing leading positional parameters in callable types, a common pattern for decorators that inject dependencies.
- **B — Incorrect.** TypeGuard narrows a type after a predicate check; it does not transform callable parameter lists.
- **C — Incorrect.** ClassVar marks class-level attributes.
- **D — Incorrect.** Final prevents reassignment in static typing contexts; it does not describe a callable signature.

**Hint:** Pair the construct with ParamSpec when the decorator changes the leading positional arguments.

### 2. Python object model: __init_subclass__ and cooperative inheritance (Single-select)

A base class defines `__init_subclass__(cls, **kwargs)` and calls `super().__init_subclass__(**kwargs)`. What is the main reason to forward the call with super()?

A. It forces the subclass to become an abstract class.  
B. It allows other classes in the method resolution order to participate in subclass initialization and consume their own keyword arguments.  
C. It invokes the subclass's __init__ method immediately.  
D. It disables multiple inheritance.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Abstractness is controlled through mechanisms such as ABC and abstractmethod, not by this super call.
- **B — Correct.** Cooperative __init_subclass__ implementations can pass remaining keyword arguments along the MRO so mixins and other base classes can process their own configuration.
- **C — Incorrect.** __init_subclass__ runs when a subclass is created; it is not a call to an instance initializer.
- **D — Incorrect.** Cooperative super usage is particularly helpful in multiple-inheritance hierarchies.

**Hint:** Think about a class hierarchy where several base classes each need to inspect different class-definition keywords.

### 3. Python concurrency: threading.Event (Single-select)

Two threads need a simple one-way notification: one thread waits until another thread signals that initialization is complete. Which standard-library primitive is designed for this?

A. `threading.Event`  
B. `threading.Lock` only  
C. `queue.PriorityQueue`  
D. `threading.Barrier`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Event maintains a flag that one thread can set and other threads can wait on. Once set, waiters are released and subsequent waits return immediately until the flag is cleared.
- **B — Incorrect.** A Lock provides mutual exclusion, not a persistent notification flag.
- **C — Incorrect.** PriorityQueue transfers ordered items between threads; it is not the simplest one-way readiness signal.
- **D — Incorrect.** Barrier coordinates a fixed group of threads that must all reach a synchronization point.

**Hint:** The primitive's name describes a signal that can be set and waited for.

### 4. Vector class: implementing a numeric conversion (Single-select)

A Vector represents a scalar magnitude only when it has exactly one component. Which special method should be implemented to support `float(vector)` with validation of that one-component requirement?

A. `__index__`  
B. `__float__`  
C. `__int__`  
D. `__complex__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __index__ is intended for lossless integer-like conversion, such as contexts requiring an integer index.
- **B — Correct.** __float__ defines conversion through float(obj). The method can raise TypeError or ValueError if the Vector does not meet the chosen scalar contract.
- **C — Incorrect.** __int__ defines integer conversion, not float conversion.
- **D — Incorrect.** __complex__ defines conversion to a complex number.

**Hint:** Match the built-in conversion function with its corresponding data-model method.

### 5. pytest: customizing test collection through a conftest hook (Single-select)

A project wants to add custom command-line options and use them during test collection. Which hook is intended for registering options with pytest's parser?

A. `pytest_addoption(parser)`  
B. `pytest_collection_finish(session)`  
C. `pytest_runtest_call(item)`  
D. `pytest_unconfigure(config)`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** pytest_addoption receives the parser and is used by plugins or conftest.py to register custom command-line options.
- **B — Incorrect.** collection_finish runs after collection has completed.
- **C — Incorrect.** runtest_call runs when the test function itself is about to execute.
- **D — Incorrect.** unconfigure runs during pytest shutdown and is not used to register parser options.

**Hint:** Look for the hook whose name explicitly describes adding options.

### 6. pytest: distinguishing xfail from skip (Multi-select)

Which statements about pytest's `xfail` and `skip` behavior are correct? Select all that apply.

A. A skipped test is not executed.  
B. An expected-failure test is normally executed, and a failure is reported as XFAIL.  
C. With `xfail(strict=True)`, a test that unexpectedly passes is reported as a failure (XPASS treated as failure).  
D. `skip` and `xfail` are interchangeable labels with identical execution behavior.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** skip marks a test as not applicable or unavailable and prevents its test body from running.
- **B — Correct.** xfail generally runs the test and records a failing outcome as expected.
- **C — Correct.** strict=True makes an unexpected pass fail the test session, preventing stale xfail markers from silently remaining.
- **D — Incorrect.** skip avoids executing the test, while xfail is intended to execute it and expect a failure.

**Hint:** Ask whether the test body runs and what happens if an expected failure turns into a pass.

### 7. Git: finding commits that changed a string (True / False)

The command `git log -S'old_api_name' -- path/to/file.py` can search commit history for changes in the number of occurrences of the specified string in that file.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** The -S option (pickaxe search) finds commits where the count of the given string changes in the diff for the selected paths.
- **B — Incorrect.** This is a supported Git history-search technique; it differs from -G, which searches added or removed lines using a regular expression.

**Hint:** Distinguish a change in the number of string occurrences from a regex match in changed lines.

### 8. Big O: amortized cost of repeated set insertion (True / False)

For ordinary Python set insertion under expected hash-table behavior, inserting n distinct elements one by one has expected O(n) total time, even though an individual insertion can occasionally trigger a resize and take O(n).

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Expected amortized insertion cost is O(1), so n insertions take expected O(n) total time. Occasional resizing is paid for across many insertions.
- **B — Incorrect.** A resize can be expensive individually, but that does not make every insertion O(n).

**Hint:** Separate the worst-case cost of one resize from the amortized cost across a sequence of insertions.

### 9. Two Sum: returning the lexicographically smallest index pair (Multi-select)

An API must return the lexicographically smallest valid pair `(i, j)`, with `i < j`, among all pairs whose values sum to target. Which statements are correct? Select all that apply.

A. A one-pass hash-map solution can store the earliest index for each value and update the best pair when it finds a match.  
B. Returning immediately on the first match is always correct for lexicographic ordering.  
C. To compare candidate pairs, compare i first and then j when i values are equal.  
D. If duplicate values occur, overwriting an earlier stored index with a later one is always harmless.

**Correct answers: A, C**

**Option explanations:**
- **A — Correct.** Retaining the earliest index for each value preserves useful candidates; evaluating matches and comparing index pairs can produce the lexicographically smallest pair.
- **B — Incorrect.** A later-discovered pair can have a smaller first index than an earlier-discovered match, depending on the scan order and input.
- **C — Correct.** Lexicographic ordering compares the first component, then the second when the first components tie.
- **D — Incorrect.** Replacing the earliest index with a later duplicate can discard the smallest possible first index and change the required result.

**Hint:** The API's ordering contract is about indices, not the order in which matches happen to be discovered.

### 10. Debugging: Python warnings as errors (Single-select)

A CI pipeline should fail when code emits a normally non-fatal DeprecationWarning. Which Python command-line option can turn warnings into exceptions?

A. `-B`  
B. `-W error::DeprecationWarning`  
C. `-O`  
D. `-X dev` only

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** -B prevents writing .pyc files; it does not change warning handling.
- **B — Correct.** The -W option accepts warning filters. This filter makes DeprecationWarning instances errors, causing them to raise as exceptions.
- **C — Incorrect.** -O enables optimized mode and removes assert statements; it is unrelated to warning filters.
- **D — Incorrect.** Development mode enables additional runtime checks and warning behavior, but the explicit filter for a particular warning category is the direct and precise option.

**Hint:** Python's warning filter syntax can specify an action and a warning category.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | typing.Concatenate |
| 2 | B | Cooperative __init_subclass__ |
| 3 | A | threading.Event |
| 4 | B | Vector __float__ |
| 5 | A | pytest_addoption |
| 6 | A, B, C | pytest skip and xfail |
| 7 | True | git log -S |
| 8 | True | Set insertion amortized complexity |
| 9 | A, C | Lexicographically smallest Two Sum pair |
| 10 | B | Python warning filters |

## Completion checklist

- [ ] I can use Concatenate with ParamSpec for decorators that inject a leading argument.
- [ ] I understand cooperative __init_subclass__ calls across a class hierarchy.
- [ ] I can use threading.Event for one-way thread notification.
- [ ] I can implement a validated float conversion for a one-dimensional Vector.
- [ ] I know how pytest_addoption registers custom command-line arguments.
- [ ] I can explain the execution difference between skip and xfail.
- [ ] I can search Git history with the -S pickaxe option.
- [ ] I understand amortized O(1) insertion and occasional hash-table resizing.
- [ ] I can reason about lexicographic index ordering in Two Sum.
- [ ] I can turn selected Python warnings into exceptions in CI.
