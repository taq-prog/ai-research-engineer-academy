# Python Week 001 — Quiz 30 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python runtime, memory management, async programming, Vector class, pytest, Git, algorithms and complexity.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python descriptors: functools.cached_property (Single-select)

A class has an expensive read-only property that should be calculated on first access and then reused from the instance's attribute storage. Which standard-library decorator is designed for this behavior?

A. `functools.cached_property`  
B. `property`  
C. `functools.lru_cache`  
D. `classmethod`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** cached_property computes the value on first attribute access and stores it in the instance dictionary. Later accesses normally retrieve the stored value instead of calling the getter again.
- **B — Incorrect.** property creates a managed attribute, but its getter runs on each access unless the implementation adds its own caching.
- **C — Incorrect.** lru_cache caches function-call results based on arguments; it is not the descriptor specifically intended for per-instance cached attributes.
- **D — Incorrect.** classmethod binds the method to the class, not to a cached instance attribute.

**Hint:** The desired value is stored on the instance after its first calculation.

### 2. Python memory model: weak references (Single-select)

A registry should observe objects without keeping them alive. When no strong references to an object remain, the registry should not prevent its garbage collection. Which module provides the appropriate reference mechanism?

A. `copy`  
B. `weakref`  
C. `gc`  
D. `pickle`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** copy provides shallow and deep copying utilities; copied references are not weak references.
- **B — Correct.** weakref provides references that do not keep their referents alive. A weak reference can return the object while it exists and return None after it has been collected.
- **C — Incorrect.** gc exposes cyclic garbage-collector controls and inspection functions, but weakref is the direct API for non-owning references.
- **D — Incorrect.** pickle serializes and deserializes object graphs; it does not provide non-owning references.

**Hint:** The requirement is observation without extending the object's lifetime.

### 3. Python runtime: reloading an imported module (Single-select)

A program calls `importlib.reload(module)`. Which statement best describes what happens to names that were previously imported using `from module import item`?

A. Every previously imported name is automatically rebound to the newly defined object.  
B. The local name remains bound to the object it referenced before reload; it is not automatically rebound.  
C. The entire Python process restarts and imports the module from scratch.  
D. All existing instances of classes from the module are transparently replaced with instances of the reloaded classes.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Reloading updates the module's namespace, but names copied into another namespace by a prior from-import are not automatically rebound.
- **B — Correct.** A statement such as `from module import item` binds a separate name in the importing namespace. Reloading module does not update that binding; importing the name again or accessing module.item is needed.
- **C — Incorrect.** reload re-executes the module code in the existing module object; it does not restart the interpreter.
- **D — Incorrect.** Existing instances and references are not automatically recreated. Reloading can therefore leave old and new class objects coexisting.

**Hint:** Distinguish the module namespace from names that were copied into another namespace.

### 4. Vector class: implementing integer-index conversion (Single-select)

A custom numeric Vector type represents an integer index and should support use in contexts such as `range(vector)` or sequence indexing, where Python requires an integer-like object. Which special method should it implement?

A. `__int__`  
B. `__index__`  
C. `__trunc__`  
D. `__len__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __int__ supports explicit conversion with int(value), but it does not by itself satisfy Python's integer-index protocol.
- **B — Correct.** __index__ returns an integer and is used when an exact integer index is required, including range arguments and sequence indices.
- **C — Incorrect.** __trunc__ supports truncation toward zero; it is not the indexing protocol.
- **D — Incorrect.** __len__ reports an object's length and may support truth testing; it does not define integer conversion for indexing.

**Hint:** The protocol is stricter than general numeric conversion: it must provide an exact integer.

### 5. pytest: running doctests in modules (Single-select)

A project documents small examples inside Python docstrings and wants pytest to execute those examples as tests. Which command-line option enables collection of doctests from Python modules?

A. `--doctest-modules`  
B. `--capture=tee-sys`  
C. `--strict-markers`  
D. `--import-mode=importlib`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** --doctest-modules tells pytest to search imported Python modules for doctest examples in docstrings.
- **B — Incorrect.** This controls output capture behavior; it does not enable doctest collection.
- **C — Incorrect.** This makes unknown markers an error, improving marker validation.
- **D — Incorrect.** This changes how test modules are imported, not whether docstring examples are collected.

**Hint:** Look for the pytest option whose name explicitly mentions doctest and modules.

### 6. asyncio: moving blocking work off the event loop (Multi-select)

An async application must call a blocking, synchronous function without blocking the event loop. Which statements about `asyncio.to_thread()` are correct? Select all that apply.

A. It runs the synchronous function in a separate thread and returns an awaitable.  
B. It is useful for making blocking I/O-bound calls without blocking the event-loop thread.  
C. It turns CPU-bound Python code into automatically parallel Python bytecode execution across all CPU cores.  
D. It propagates the current contextvars.Context into the worker thread.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** to_thread schedules the synchronous callable to run in a worker thread; its result is obtained by awaiting the returned coroutine.
- **B — Correct.** It is particularly useful for blocking I/O operations that would otherwise stall the event loop.
- **C — Incorrect.** It does not guarantee CPU parallelism for pure Python code; the GIL generally limits simultaneous execution of Python bytecode in standard CPython builds.
- **D — Correct.** to_thread propagates the current contextvars context, which is useful for request-scoped or task-scoped context.

**Hint:** Separate the event-loop responsiveness benefit from claims about CPU parallelism.

### 7. Git: reusing recorded conflict resolutions (True / False)

After resolving a merge conflict, Git's `rerere` feature can record the resolution and may reuse it if Git encounters the same conflict again.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** rerere means reuse recorded resolution. When enabled, Git records how a conflict was resolved and can apply that resolution to a later occurrence of the same conflict.
- **B — Incorrect.** Reusing recorded conflict resolutions is exactly the purpose of rerere. The reused result should still be reviewed and tested.

**Hint:** The feature name expands to “reuse recorded resolution.”

### 8. Algorithms: lazy merging of sorted iterables (True / False)

For `k` already-sorted input iterables containing a total of `N` elements, `heapq.merge(*iterables)` produces a sorted output lazily. A typical heap-based implementation uses O(k) auxiliary storage and O(N log k) time.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** heapq.merge maintains a small heap containing the current candidate from each non-empty input. Each emitted element requires heap work proportional to log k, and the merge is lazy rather than materializing all N elements.
- **B — Incorrect.** The stated bounds describe the usual heap-based merge behavior, assuming the inputs are already sorted.

**Hint:** The heap tracks one current candidate per input, not every element in all inputs.

### 9. asyncio: behavior of gather(return_exceptions=True) (Multi-select)

Consider:

```python
results = await asyncio.gather(task_a(), task_b(), return_exceptions=True)
```

Which statements are correct? Select all that apply.

A. The awaitables are scheduled so they can make progress concurrently on the event loop.  
B. An exception raised by one awaitable is returned as an element in the results list rather than immediately being propagated by gather.  
C. The results preserve the order of the awaitables passed to gather, not the order in which they finish.  
D. Setting return_exceptions=True guarantees that gather itself can never be cancelled.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** gather schedules the supplied coroutines/awaitables and allows them to progress concurrently according to the event loop.
- **B — Correct.** With return_exceptions=True, exceptions are treated as result values in the returned list.
- **C — Correct.** Result positions correspond to the original argument order, even when completion order differs.
- **D — Incorrect.** The gather operation itself can still be cancelled; cancellation of gather propagates cancellation to unfinished awaitables.

**Hint:** Separate child-task outcomes, result ordering, and cancellation of the gather operation itself.

### 10. Two Sum: binary search versus hash lookup (Single-select)

A Two Sum implementation sorts a copy of an input array and, for each element, uses binary search to find its complement. What is the overall time complexity in terms of n, assuming each binary search takes O(log n)?

A. O(n)  
B. O(log n)  
C. O(n log n)  
D. O(n² log n)

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** This omits the sorting and the repeated binary searches.
- **B — Incorrect.** A single binary search is O(log n), but the algorithm performs one search for each of n elements.
- **C — Correct.** Sorting costs O(n log n), and n binary searches cost O(n log n), so the total remains O(n log n).
- **D — Incorrect.** This would overcount the work; there are n searches, each logarithmic, not n² searches.

**Hint:** Add the sorting cost to the cost of n separate binary searches.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | functools.cached_property |
| 2 | B | weak references |
| 3 | B | importlib.reload |
| 4 | B | Vector __index__ |
| 5 | A | pytest doctest modules |
| 6 | A, B, D | asyncio.to_thread |
| 7 | True | git rerere |
| 8 | True | heapq.merge complexity |
| 9 | A, B, C | asyncio.gather |
| 10 | C | Two Sum with binary search |

## Completion checklist

- [ ] I can explain how cached_property stores a computed value on an instance.
- [ ] I understand how weak references differ from strong references.
- [ ] I know why from-import names are not automatically rebound by importlib.reload().
- [ ] I can distinguish __index__ from __int__.
- [ ] I can run doctests in Python modules with pytest.
- [ ] I understand when asyncio.to_thread() is useful and what it does not guarantee.
- [ ] I can explain how Git rerere reuses conflict resolutions.
- [ ] I can reason about the time and auxiliary-space complexity of heapq.merge().
- [ ] I understand gather result ordering, exception handling, and cancellation.
- [ ] I can calculate the complexity of sorting followed by repeated binary searches.
