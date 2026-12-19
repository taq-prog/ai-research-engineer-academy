# Python Week 001 — Quiz 33 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python standard library, object model, typing, Vector class, pytest, Git, algorithms, serialization and profiling.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python standard library: functools.cached_property invalidation (Single-select)

A class uses `@functools.cached_property` to calculate an expensive value from instance attributes. Later, one of those attributes changes, and the cached result must be recomputed on the next access. What is the usual way to invalidate the cached value?

A. Delete the cached attribute from the instance with `del instance.value`.  
B. Call `instance.value.clear()` regardless of the cached value's type.  
C. Call `functools.cached_property.invalidate(instance, "value")`.  
D. Reassign the class's property descriptor on every instance.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** cached_property stores its computed result as an instance attribute. Deleting that attribute allows the descriptor to compute and cache the value again on the next access.
- **B — Incorrect.** The cached value may not be a mutable container, and clearing it is not the invalidation protocol.
- **C — Incorrect.** cached_property does not provide a standard invalidate() method with this signature.
- **D — Incorrect.** Replacing the class descriptor is unnecessary and would affect the class rather than just one instance's cached value.

**Hint:** The computed result is stored on the instance under the property name.

### 2. Python object model: __init_subclass__ keyword forwarding (Single-select)

A base class defines `__init_subclass__(cls, *, category, **kwargs)` and then calls `super().__init_subclass__(**kwargs)`. Why is forwarding the remaining keyword arguments important in cooperative multiple inheritance?

A. It allows other classes in the method resolution order to process their own class-definition keywords.  
B. It forces every subclass to inherit directly from object.  
C. It converts all class attributes into dataclass fields.  
D. It prevents the subclass from having more than one base class.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Cooperative class initialization passes unconsumed keyword arguments along the MRO so other participating base classes can handle their own options.
- **B — Incorrect.** super() follows the method resolution order; forwarding does not force direct inheritance from object.
- **C — Incorrect.** __init_subclass__ keyword forwarding has no automatic dataclass-field behavior.
- **D — Incorrect.** The mechanism supports cooperative multiple inheritance rather than prohibiting it.

**Hint:** Think about how each class in a cooperative MRO gets a chance to consume its own keyword arguments.

### 3. Python typing: typing.Annotated (Single-select)

A library wants to attach metadata such as a validation range to a type annotation while preserving the underlying type for type checkers. Which typing construct is designed for this?

A. `typing.Annotated[int, "range:0..100"]`  
B. `typing.Final[int]`  
C. `typing.ClassVar[int]`  
D. `typing.NoReturn`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Annotated[T, metadata...] associates runtime-accessible metadata with a type while retaining T as the underlying type for tools that do not interpret the metadata.
- **B — Incorrect.** Final indicates that a name should not be reassigned or overridden; it does not attach arbitrary metadata.
- **C — Incorrect.** ClassVar marks an annotation as a class variable, primarily for static type checkers.
- **D — Incorrect.** NoReturn describes a function that does not return normally; it is not a metadata wrapper for another type.

**Hint:** The construct literally means “a type plus additional annotation metadata.”

### 4. Vector class: implementing the context manager protocol (Single-select)

A Vector object temporarily acquires an external resource and should support:

```python
with vector as active:
    ...
```

Which pair of special methods defines the synchronous context manager protocol?

A. `__enter__` and `__exit__`  
B. `__iter__` and `__next__`  
C. `__aenter__` and `__aexit__`  
D. `__open__` and `__close__`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** A synchronous with statement calls __enter__ to obtain the bound value and __exit__ when leaving the block, including during exception handling.
- **B — Incorrect.** These methods define the iterator protocol.
- **C — Incorrect.** These methods define the asynchronous context manager protocol used with async with.
- **D — Incorrect.** __open__ and __close__ are not the standard context manager special methods.

**Hint:** Distinguish the synchronous `with` protocol from `async with`.

### 5. pytest: custom command-line options (Single-select)

A pytest plugin adds a command-line option using `parser.addoption("--region", ...)`. During a test, how can a fixture obtain the value supplied by the user?

A. Read it from `request.config.getoption("--region")`.  
B. Read it from `request.param["--region"]` in every fixture.  
C. Call `pytest.getoption("--region")` from any module.  
D. Read it from `sys.argv[0]`.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** A fixture can access the pytest Config through request.config and retrieve registered command-line options with getoption().
- **B — Incorrect.** request.param is used for parametrized fixtures; it is not the general storage for command-line options.
- **C — Incorrect.** pytest does not expose a general module-level pytest.getoption() API for this purpose.
- **D — Incorrect.** sys.argv[0] is normally the script or executable name, not the parsed value of a named pytest option.

**Hint:** The fixture's request object gives access to the active pytest configuration.

### 6. pytest: fixture finalizer registration (Multi-select)

A fixture needs to register cleanup immediately after acquiring a resource, even if later setup steps fail before the fixture reaches its `yield`. Which statements about `request.addfinalizer()` are correct? Select all that apply.

A. A finalizer can be registered with `request.addfinalizer(cleanup)`.  
B. Registered finalizers are run when the fixture's scope is torn down.  
C. A finalizer registered before a later setup failure can still be executed during teardown.  
D. A finalizer is guaranteed to run immediately after the line that registers it.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** request.addfinalizer() registers a callable for fixture teardown.
- **B — Correct.** Pytest runs registered finalizers when the fixture instance is torn down according to its scope.
- **C — Correct.** Registering cleanup immediately after acquiring a resource ensures pytest knows about it even if subsequent setup code raises.
- **D — Incorrect.** Registration schedules cleanup for teardown; it does not execute the finalizer immediately.

**Hint:** Register cleanup as soon as the resource exists, rather than waiting until all setup code has completed.

### 7. Git: inspecting the object type (True / False)

The command `git cat-file -t <object>` prints the type of a Git object, such as `blob`, `tree`, `commit` or `tag`.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** cat-file with -t reports the object type for the supplied object name or identifier.
- **B — Incorrect.** The -t option is specifically intended to display the object's type; -p is used to pretty-print its contents.

**Hint:** The option is a short form of the word “type.”

### 8. Algorithms: union-find with path compression (True / False)

In a disjoint-set union structure using union by rank or size together with path compression, a sequence of m operations on n elements has amortized time O(m α(n)), where α is the inverse Ackermann function.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** The combination of path compression and union by rank or size gives an amortized inverse-Ackermann bound per operation.
- **B — Incorrect.** The bound is not generally O(log n) per operation when both optimizations are used; the amortized complexity is much closer to constant for practical input sizes.

**Hint:** Recall the very slowly growing inverse Ackermann function associated with optimized disjoint-set operations.

### 9. Serialization: pickle protocol and compatibility (Multi-select)

A Python service stores objects with pickle and later reads them in another deployment. Which statements are correct? Select all that apply.

A. Pickle data should be loaded only from trusted sources because unpickling can execute arbitrary code.  
B. Specifying a pickle protocol can help control compatibility with Python versions that support that protocol.  
C. Pickle is a language-neutral interchange format intended to be safely readable by arbitrary non-Python programs.  
D. A class's importable module and qualified name can matter when unpickling instances of that class.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Unpickling untrusted data can execute arbitrary code; pickle must not be treated as a safe data format for untrusted input.
- **B — Correct.** The protocol version controls the serialization format features used, so choosing a supported protocol can improve compatibility across Python environments.
- **C — Incorrect.** Pickle is Python-specific and is not designed as a language-neutral, safe interchange format.
- **D — Correct.** For many user-defined classes, pickle records a reference to the class by module and qualified name; the corresponding definition must be importable when loading.

**Hint:** Consider both the security model and how pickle locates user-defined classes during loading.

### 10. Profiling: cProfile cumulative time (Single-select)

A developer runs cProfile and wants to identify functions that contribute the most total time, including time spent in functions they call. Which report sort key is most useful?

A. `cumulative`  
B. `calls`  
C. `filename`  
D. `line`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The cumulative sort key includes time spent in a function and its subcalls, helping identify expensive call paths.
- **B — Incorrect.** calls sorts by the number of calls, not by total time contribution.
- **C — Incorrect.** filename sorts entries by source filename.
- **D — Incorrect.** line sorts entries by source line number.

**Hint:** The requested metric includes time spent below the current function in the call tree.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | cached_property invalidation |
| 2 | A | cooperative __init_subclass__ |
| 3 | A | typing.Annotated |
| 4 | A | Vector context manager protocol |
| 5 | A | pytest config.getoption |
| 6 | A, B, C | pytest request.addfinalizer |
| 7 | True | git cat-file -t |
| 8 | True | disjoint-set union complexity |
| 9 | A, B, D | pickle security and compatibility |
| 10 | A | cProfile cumulative time |

## Completion checklist

- [ ] I can invalidate a cached_property value on one instance.
- [ ] I understand cooperative keyword forwarding through __init_subclass__.
- [ ] I can explain what metadata typing.Annotated carries.
- [ ] I know the synchronous context manager protocol methods.
- [ ] I can read a custom pytest option from request.config.
- [ ] I understand when and why to register fixture finalizers.
- [ ] I can inspect Git object types with cat-file.
- [ ] I can explain the amortized complexity of optimized disjoint-set union.
- [ ] I understand pickle's security and class-import requirements.
- [ ] I can use cProfile cumulative time to investigate expensive call paths.
