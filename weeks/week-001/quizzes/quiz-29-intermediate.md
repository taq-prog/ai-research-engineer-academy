# Python Week 001 — Quiz 29 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python typing: TypeVarTuple for variadic generic types (Single-select)

A library defines a generic tensor-like class whose type should preserve an arbitrary number of type parameters, such as dimensions or axes. Which typing feature is designed to capture a variable-length sequence of type parameters?

A. `typing.TypeVarTuple`  
B. `typing.ParamSpec`  
C. `typing.TypeGuard`  
D. `typing.Final`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** TypeVarTuple represents a tuple of type variables and supports variadic generics, often unpacked with *Ts.
- **B — Incorrect.** ParamSpec captures a callable's parameter specification, not an arbitrary tuple of generic type parameters.
- **C — Incorrect.** TypeGuard is used for user-defined type narrowing.
- **D — Incorrect.** Final marks a name as not intended to be reassigned; it does not model variadic type parameters.

**Hint:** Think of a generic class whose type argument list can have a variable number of entries.

### 2. Python object model: __mro_entries__ (Single-select)

When Python evaluates a class definition, a base-class expression may be an object that is not itself a type. Which special method allows such an object to provide replacement base classes before the class is created?

A. `__prepare__`  
B. `__mro_entries__`  
C. `__init_subclass__`  
D. `__set_name__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __prepare__ is associated with metaclass namespace preparation.
- **B — Correct.** __mro_entries__(bases) allows a non-type base expression to return a tuple of actual bases that will be used in class creation.
- **C — Incorrect.** __init_subclass__ runs on parent classes after a subclass is created.
- **D — Incorrect.** __set_name__ notifies descriptors of the attribute name and owner class.

**Hint:** This hook transforms entries in the bases tuple before the final class object is constructed.

### 3. Python concurrency: threading.Semaphore (Single-select)

A service may process at most five concurrent jobs that use a limited external resource. Which standard-library primitive is intended to limit the number of threads that can enter a section at once?

A. `threading.Event`  
B. `threading.Semaphore(5)`  
C. `threading.Barrier(5)`  
D. `threading.local()`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Event provides a shared flag for notification, not a counter limiting concurrent access.
- **B — Correct.** Semaphore maintains a counter; acquiring decrements it and blocks when no permits remain, while releasing returns a permit.
- **C — Incorrect.** Barrier makes a group wait until a specified number of parties arrive; it does not limit resource access to five concurrent users.
- **D — Incorrect.** local provides thread-local data storage, not synchronization or capacity control.

**Hint:** A counting synchronization primitive can represent a fixed number of available permits.

### 4. Vector class: implementing matrix multiplication with a fallback (Single-select)

A Vector class implements `__matmul__` and wants Python to try the other operand's reflected implementation when the left operand does not support the operation. Which special method is the reflected counterpart?

A. `__rmatmul__`  
B. `__imatmul__`  
C. `__matmul_reverse__`  
D. `__rmul__`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** __rmatmul__ is the reflected @ operation, considered when the left operand's operation cannot handle the operands.
- **B — Incorrect.** __imatmul__ implements the in-place @= operation.
- **C — Incorrect.** __matmul_reverse__ is not a Python data-model method.
- **D — Incorrect.** __rmul__ handles reflected multiplication with *, not matrix multiplication with @.

**Hint:** Reflected operators use the r-prefix, while keeping the same operator name.

### 5. pytest: sharing fixtures from a plugin (Single-select)

A team packages reusable pytest fixtures in an installed Python package and wants test projects to enable them through pytest's plugin mechanism. Which approach is appropriate?

A. Register the plugin using the `pytest11` entry-point group in package metadata.  
B. Put every fixture into Python's built-in `site.py` module.  
C. Name the package `conftest.py` so pytest imports it automatically from anywhere.  
D. Add the fixture names to `__all__` in the test module.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** pytest discovers installed third-party plugins through entry points in the pytest11 group; packaging metadata can register the plugin module.
- **B — Incorrect.** site.py is not pytest's fixture plugin registration mechanism.
- **C — Incorrect.** conftest.py is discovered according to the test directory hierarchy; a package is not automatically loaded everywhere just because of its name.
- **D — Incorrect.** __all__ controls wildcard imports and does not register pytest plugins.

**Hint:** Think about Python package metadata and the entry-point group used by pytest plugins.

### 6. pytest: fixture scope and parametrized fixtures (Multi-select)

A fixture is parametrized with two values and has `scope="module"`. Which statements are correct? Select all that apply.

A. Each parameter value can produce a separate fixture instance during the module's test run.  
B. Tests using the fixture can be run once per parameter value, depending on how they are collected and selected.  
C. The fixture is guaranteed to be instantiated exactly once total, regardless of its parameter values.  
D. A test can inspect the current parameter through the `request.param` attribute.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Parametrized fixtures create distinct fixture instances for their parameter cases, subject to fixture scope and collection.
- **B — Correct.** Pytest generates test cases for fixture parameters; selected tests execute for the relevant parameter combinations.
- **C — Incorrect.** Module scope controls reuse within a parameter instance and scope boundary; it does not collapse distinct parameter values into one instance.
- **D — Correct.** The request fixture exposes the active parameter as request.param for a parametrized fixture.

**Hint:** Scope controls reuse, while parametrization creates multiple cases. Do not confuse those two dimensions.

### 7. Git: comparing the working tree with a specific commit (True / False)

The command `git diff <commit> -- path/to/file.py` can compare the specified path in the working tree against the version recorded in the given commit.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** With a commit and pathspec, git diff compares that commit's version of the path with the working tree version.
- **B — Incorrect.** The command supports comparing a commit with the working tree; it does not require both sides to be commit references.

**Hint:** git diff can compare commits, the index, and the working tree depending on which arguments are supplied.

### 8. Big O: repeated list slicing in a loop (True / False)

If a loop runs n times and each iteration creates a slice containing a number of elements proportional to n, the total time spent copying slice elements can be O(n²).

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** A list slice copies references for the selected elements. If each of n iterations copies Θ(n) elements, total copying work is Θ(n²).
- **B — Incorrect.** Slicing is not generally O(1) for a non-empty range; the selected elements must be copied into a new list.

**Hint:** Count the number of references copied per iteration, then multiply by the number of iterations.

### 9. Two Sum: returning unique value pairs rather than index pairs (Multi-select)

An API must return each distinct value pair exactly once, with the smaller value first, even if the input contains duplicates. Which statements are correct? Select all that apply.

A. A set of normalized pairs such as `(min(x, y), max(x, y))` can deduplicate repeated value pairs.  
B. A frequency map or two-pointer approach can avoid emitting the same value pair repeatedly.  
C. Every occurrence of a value pair must appear in the output once for every matching index combination.  
D. Sorting the input and skipping repeated left/right values after finding a match can help produce unique pairs.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Normalizing the order and storing pairs in a set ensures that the same value pair is emitted only once.
- **B — Correct.** Both approaches can account for duplicates while preserving a unique-value-pair contract.
- **C — Incorrect.** That describes counting or returning index pairs, not returning each distinct value pair once.
- **D — Correct.** In a sorted two-pointer solution, skipping equal values after recording a match avoids duplicate output pairs.

**Hint:** Focus on the output contract: distinct values, not all combinations of indices.

### 10. Debugging: inspecting garbage-collector tracked objects (Single-select)

A Python process appears to retain many objects. Which standard-library module provides functions such as `get_objects()` and `get_referrers()` for inspecting objects tracked by the cyclic garbage collector?

A. `gc`  
B. `tracemalloc`  
C. `dis`  
D. `inspect`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The gc module exposes the cyclic garbage collector interface, including get_objects() and get_referrers() for inspecting tracked objects and references.
- **B — Incorrect.** tracemalloc traces memory allocations and compares snapshots; it does not provide the garbage collector's tracked-object API.
- **C — Incorrect.** dis disassembles Python bytecode.
- **D — Incorrect.** inspect provides introspection for live objects, callables, frames and source information, but not the cyclic GC's get_objects() interface.

**Hint:** Look for the module whose name directly refers to garbage collection.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | typing.TypeVarTuple |
| 2 | B | __mro_entries__ |
| 3 | B | threading.Semaphore |
| 4 | A | Vector __rmatmul__ |
| 5 | A | pytest11 plugin entry points |
| 6 | A, B, D | Parametrized fixture scope |
| 7 | True | git diff against a commit |
| 8 | True | List slicing complexity |
| 9 | A, B, D | Unique-value Two Sum |
| 10 | A | gc tracked objects |

## Completion checklist

- [ ] I can explain when TypeVarTuple is useful for variadic generic types.
- [ ] I understand how __mro_entries__ can replace non-type base expressions.
- [ ] I can use a Semaphore to limit concurrent access to a resource.
- [ ] I know the reflected method for the @ operator.
- [ ] I understand how pytest discovers installed plugins through pytest11 entry points.
- [ ] I can reason about parametrized fixtures together with fixture scope.
- [ ] I can compare a working-tree path with a specific Git commit.
- [ ] I can calculate the cost of repeated list slicing.
- [ ] I can distinguish unique value pairs from index-pair results in Two Sum.
- [ ] I know how to inspect objects tracked by Python's cyclic garbage collector.
