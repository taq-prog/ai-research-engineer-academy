# Python Week 001 — Quiz 22 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python built-ins: zip with strict length checking (Single-select)

What happens when this code runs in Python 3.10 or later?

```python
pairs = list(zip([1, 2, 3], ["a", "b"], strict=True))
```

A. It returns [(1, "a"), (2, "b")] and silently ignores the extra item.  
B. It returns [(1, "a"), (2, "b"), (3, None)].  
C. It raises ValueError because the iterables have different lengths.  
D. It raises TypeError because strict=True is not supported by zip.

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** Ordinary zip stops when the shortest iterable is exhausted, but strict=True changes this behavior by detecting unequal lengths.
- **B — Incorrect.** zip does not pad missing values with None; itertools.zip_longest is designed for padding behavior.
- **C — Correct.** With strict=True, zip raises ValueError if the input iterables do not all have the same length.
- **D — Incorrect.** The strict parameter was added to the built-in zip in Python 3.10.

**Hint:** Compare the behavior of ordinary zip with the explicit strict length check.

### 2. Dataclasses: mutable defaults and default_factory (Single-select)

You want every instance of this dataclass to receive its own empty list. Which declaration is correct?

```python
from dataclasses import dataclass, field

@dataclass
class Batch:
    items: list[int] = field(???)
```

A. `default=[]`  
B. `default_factory=list`  
C. `default_factory=lambda: None`  
D. `init=False`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** A shared mutable default is unsafe and dataclasses reject many unhashable mutable defaults to prevent this common bug.
- **B — Correct.** default_factory is called for each new instance, producing a fresh list each time.
- **C — Incorrect.** This creates None rather than an empty list, so it does not satisfy the field's intended value.
- **D — Incorrect.** init=False controls whether the field appears as a parameter in the generated initializer; it does not create a fresh list.

**Hint:** You need a callable that creates the value separately for each instance.

### 3. OOP: customizing subclass creation with __init_subclass__ (Single-select)

When is a base class's `__init_subclass__` method normally called?

A. Whenever an instance of a subclass is initialized.  
B. When a new subclass is created.  
C. Every time a subclass method is overridden.  
D. Only when the subclass is decorated with @dataclass.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Instance initialization is handled by __init__, not __init_subclass__.
- **B — Correct.** Python invokes __init_subclass__ on the parent class as part of creating a subclass, allowing a base class to validate or register subclasses.
- **C — Incorrect.** Overriding an individual method does not itself trigger this hook.
- **D — Incorrect.** The hook is part of Python's class creation protocol and does not require dataclasses.

**Hint:** The method name refers to the creation of a subclass, not an instance.

### 4. Vector class: unary negation (Single-select)

A Vector should support the expression `-vector` by returning a new Vector whose components are the negatives of the original components. Which special method should be implemented?

A. `__sub__`  
B. `__neg__`  
C. `__invert__`  
D. `__abs__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __sub__ implements binary subtraction such as vector_a - vector_b.
- **B — Correct.** __neg__ implements unary negation with the - operator.
- **C — Incorrect.** __invert__ implements the bitwise inversion operator ~.
- **D — Incorrect.** __abs__ implements abs(vector), commonly used for a magnitude or absolute-value operation.

**Hint:** Distinguish unary minus from binary subtraction.

### 5. pytest: automatically using a fixture (Single-select)

A fixture should run for every test in a module even when individual test functions do not list it as an argument. Which fixture option is intended for this?

A. `autouse=True`  
B. `scope="session"`  
C. `params=[]`  
D. `name="automatic"`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** An autouse fixture is requested automatically for tests within its applicable scope, without being named as a test parameter.
- **B — Incorrect.** Scope controls fixture lifetime and caching, not whether tests request it automatically.
- **C — Incorrect.** params enables parametrization of a fixture; it does not make the fixture automatically active.
- **D — Incorrect.** name changes the fixture's registered name, not its automatic-use behavior.

**Hint:** Look for the fixture option that means it is used without being explicitly requested.

### 6. pytest: collection hooks (Multi-select)

A team wants to customize the list of tests after pytest has collected them, for example by reordering or deselecting items. Which statements are correct? Select all that apply.

A. The `pytest_collection_modifyitems` hook can inspect and modify the collected test items.  
B. The hook is called before test collection begins.  
C. A conftest.py file can define this hook for the directory tree where it applies.  
D. The hook is a normal test fixture and must be requested as a function argument.

**Correct answers: A, C**

**Option explanations:**
- **A — Correct.** pytest_collection_modifyitems receives the session and collected items, and plugins can modify the item list.
- **B — Incorrect.** The hook runs after collection has produced the items, as its name indicates.
- **C — Correct.** conftest.py can provide local pytest hooks and fixtures for tests under its directory.
- **D — Incorrect.** It is a pytest hook specification, not a fixture injected into test functions.

**Hint:** Focus on the stage of the test lifecycle when the hook runs and where local hooks can be declared.

### 7. Git workflow: git stash apply versus pop (True / False)

After successfully applying a stash with `git stash apply`, the stash entry normally remains in the stash list; `git stash pop` applies the changes and removes the entry if the application succeeds.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** apply leaves the stash entry available for reuse; pop combines applying with dropping the entry after a successful application.
- **B — Incorrect.** The distinction between retaining and dropping the stash entry is the key difference between these commands.

**Hint:** Think about whether the command also cleans up the saved stash entry.

### 8. Big O: binary heap operations (Single-select)

A program maintains a min-heap with n elements using Python's heapq module. What is the typical time complexity of one `heappush` or one `heappop` operation?

A. O(1) for both operations.  
B. O(log n) for both operations.  
C. O(n) for both operations.  
D. O(n log n) for both operations.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Each operation may need to move an element along the heap's height to restore the heap invariant.
- **B — Correct.** A binary heap has height O(log n), and insertion or removal requires at most a path proportional to that height.
- **C — Incorrect.** A heap does not scan all elements for each insertion or root removal.
- **D — Incorrect.** O(n log n) is the typical complexity of building a sorted result by repeated heap operations, not one operation.

**Hint:** A binary heap is a nearly complete tree, so consider its height.

### 9. Two Sum: validating integer inputs (Multi-select)

An API contract says that Two Sum accepts integers but explicitly excludes booleans. In Python, `bool` is a subclass of `int`. Which validation approaches correctly reject booleans while accepting ordinary integers? Select all that apply.

A. Use `type(value) is int`.  
B. Use `isinstance(value, int)` alone.  
C. Use `isinstance(value, int) and not isinstance(value, bool)`.  
D. Use `value == int(value)`.

**Correct answers: A, C**

**Option explanations:**
- **A — Correct.** Exact type comparison accepts int instances but rejects bool values, whose exact type is bool.
- **B — Incorrect.** isinstance(True, int) is True because bool inherits from int.
- **C — Correct.** This explicitly accepts integers while excluding booleans.
- **D — Incorrect.** Equality with int(value) is not a reliable type check; values of other types can compare equal to their integer conversion.

**Hint:** Remember Python's inheritance relationship between bool and int.

### 10. Debugging: enabling Python fault handling (True / False)

Python's `faulthandler` module can help diagnose certain fatal errors, such as segmentation faults, by dumping Python tracebacks.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** faulthandler can dump tracebacks for faults such as SIGSEGV and can be enabled programmatically or with the PYTHONFAULTHANDLER environment variable.
- **B — Incorrect.** The module is specifically designed to provide traceback information when the interpreter encounters certain fatal faults.

**Hint:** Think of a diagnostic tool for crashes that may occur below ordinary Python exception handling.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | C | zip(strict=True) |
| 2 | B | Dataclass default_factory |
| 3 | B | __init_subclass__ |
| 4 | B | Vector unary negation |
| 5 | A | pytest autouse fixtures |
| 6 | A, C | pytest collection hook |
| 7 | True | Git stash apply versus pop |
| 8 | B | Heap operation complexity |
| 9 | A, C | Two Sum integer validation |
| 10 | True | faulthandler diagnostics |

## Completion checklist

- [ ] I understand how zip(strict=True) detects unequal iterable lengths.
- [ ] I can use dataclasses.field(default_factory=...) for fresh mutable defaults.
- [ ] I know when __init_subclass__ is called.
- [ ] I can implement unary negation for a Vector.
- [ ] I understand when an autouse fixture runs.
- [ ] I can explain when pytest_collection_modifyitems is called.
- [ ] I know the difference between git stash apply and git stash pop.
- [ ] I can derive the O(log n) cost of heap push/pop operations.
- [ ] I can validate integer inputs while explicitly rejecting bool values.
- [ ] I know when faulthandler can help diagnose a crash.
