# Python Week 001 — Quiz 36 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python descriptors, exception groups, Unicode, async generators, pytest hooks, Git internals, algorithms and concurrency.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python descriptors: data versus non-data descriptors (Single-select)

A descriptor defines __get__ and __set__. An instance also has an attribute with the same name in its instance dictionary. Which statement is correct during ordinary attribute lookup?

A. The data descriptor takes precedence over the instance dictionary.  
B. The instance dictionary always takes precedence over every descriptor.  
C. The descriptor is ignored because the instance dictionary already contains the name.  
D. Python raises AttributeError whenever a descriptor and instance attribute share a name.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** A descriptor that defines __set__ or __delete__ is a data descriptor. Data descriptors take precedence over an instance dictionary entry with the same name.
- **B — Incorrect.** Instance attributes generally take precedence over non-data descriptors, but not over data descriptors.
- **C — Incorrect.** The descriptor remains active; the data descriptor's lookup behavior takes precedence.
- **D — Incorrect.** Sharing a name is normal descriptor behavior and does not itself raise an exception.

**Hint:** The key distinction is whether the descriptor implements a setter or deleter.

### 2. Exceptions: ExceptionGroup subgroup selection (Single-select)

An ExceptionGroup contains several exceptions. A handler uses except* ValueError. What does this handler receive?

A. A subgroup containing the matching ValueError exceptions, while unmatched exceptions continue through exception-group handling.  
B. The entire original group, regardless of its contents.  
C. Only the first ValueError, with all other exceptions silently discarded.  
D. A plain list of the matching exceptions.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** except* matches exceptions within an exception group and handles a subgroup containing the matching exceptions; unmatched parts remain available for subsequent handling or propagation.
- **B — Incorrect.** except* performs type-based subgroup matching rather than always passing the entire original group.
- **C — Incorrect.** Matching is not limited to the first occurrence, and unmatched exceptions are not silently discarded.
- **D — Incorrect.** The handler receives an exception-group object or subgroup, not a plain list.

**Hint:** The star form performs subgroup matching within an ExceptionGroup.

### 3. Unicode: normalization forms (Single-select)

Two strings look identical to a user, but one stores an accented character as a single precomposed code point and the other stores a base character followed by a combining mark. Which standard-library function can normalize them to a common canonical representation?

A. unicodedata.normalize("NFC", text)  
B. str.encode("ascii")  
C. repr(text)  
D. locale.getpreferredencoding()

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Unicode normalization converts canonically equivalent sequences to a selected normalized form such as NFC.
- **B — Incorrect.** ASCII encoding cannot represent many accented characters and does not perform Unicode normalization.
- **C — Incorrect.** repr() produces a representation string; it does not normalize Unicode sequences.
- **D — Incorrect.** The preferred encoding reports an encoding preference, not a normalization form.

**Hint:** Look in unicodedata for the API that accepts a normalization form name.

### 4. Vector class: __round__ precision argument (Single-select)

A Vector class wants to support round(vector, ndigits), applying rounding to each component and returning a new Vector. Which method signature best matches Python's round protocol?

A. def __round__(self, ndigits=None): ...  
B. def __round__(self, precision, mode, base): ...  
C. def round(self, ndigits): ...  
D. def __precision__(self, ndigits=None): ...

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The numeric protocol uses __round__(self, ndigits=None); ndigits may be omitted or supplied.
- **B — Incorrect.** The protocol does not require precision, mode and base arguments.
- **C — Incorrect.** A method named round is not the special method used by the built-in round() function.
- **D — Incorrect.** __precision__ is not the rounding data-model method.

**Hint:** The special method name is the dunder form of the built-in operation.

### 5. pytest: modifying collected items (Single-select)

A plugin wants to add a marker to every collected test item whose name starts with test_slow_. Which hook is designed for modifying the collected items before test execution?

A. pytest_collection_modifyitems(session, config, items)  
B. pytest_runtest_teardown(item, nextitem)  
C. pytest_sessionfinish(session, exitstatus)  
D. pytest_unconfigure(config)

**Correct answer: A**

**Option explanations:**
- **A — Correct.** pytest_collection_modifyitems receives the collected items and allows plugins to add markers, reorder items or deselect items before execution.
- **B — Incorrect.** This hook runs during teardown after a test's execution phases.
- **C — Incorrect.** This hook runs at the end of the test session.
- **D — Incorrect.** This hook is for plugin cleanup when pytest is unconfigured.

**Hint:** The relevant stage is after collection but before running the tests.

### 6. pytest: hook wrapper ordering (Multi-select)

A plugin implements a hook wrapper using pytest.hookimpl(wrapper=True) for a hook that supports wrappers. Which statements are correct? Select all that apply.

A. The wrapper can execute code before and after the other hook implementations.  
B. The wrapper receives the result of the wrapped hook call when it resumes after yield.  
C. A wrapper can inspect or modify the result before returning it, subject to the hook's contract.  
D. The wrapper causes the wrapped hook implementations to run in a separate operating-system process.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** A hook wrapper surrounds the execution of other implementations, with code before and after the yield point.
- **B — Correct.** When the wrapper resumes after yield, it receives the result object from the inner hook call.
- **C — Correct.** A wrapper may inspect or modify the result, provided it respects the hook specification and wrapper semantics.
- **D — Incorrect.** Hook wrappers are an in-process plugin mechanism, not process isolation.

**Hint:** Think of a wrapper as a before/after layer around the hook call.

### 7. Git: checking whether a path is ignored (True / False)

The command git check-ignore -v <path> can show which ignore rule causes a path to be ignored, including the source file and matching line when available.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** The verbose option reports the source and pattern responsible for ignoring the path, which is useful when multiple ignore files or rules apply.
- **B — Incorrect.** The command is specifically designed to diagnose ignore matching; -v provides verbose rule information.

**Hint:** The verbose output helps answer not just whether a path is ignored, but why.

### 8. Algorithms: binary search on a monotonic predicate (True / False)

If a predicate over an ordered integer domain is monotonic—false for all values below a boundary and true for all values at or above it—binary search can find the first true value in O(log n) predicate evaluations over a finite search interval of size n.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Monotonicity lets binary search discard half of the remaining candidate interval after each predicate evaluation.
- **B — Incorrect.** The first-true boundary is a standard binary-search-on-answer pattern when the search interval is finite and the predicate is monotonic.

**Hint:** The algorithm does not need an array of sorted values; it needs an ordered search space and a monotonic decision function.

### 9. Async Python: async generator cleanup (Multi-select)

An asynchronous generator may hold resources while yielding values. Which statements about its cleanup are correct? Select all that apply.

A. An async generator can use try/finally to release resources when it is finalized.  
B. Calling await agen.aclose() requests that the generator be closed and allows its finally block to run.  
C. Breaking out of an async for loop always guarantees immediate finalization of the generator in every situation.  
D. Async generators can use async with and await inside their bodies.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** A finally block is the normal way to ensure generator-owned cleanup runs when the generator is closed.
- **B — Correct.** aclose() initiates asynchronous generator closure and executes pending finalization code, including finally blocks.
- **C — Incorrect.** Early loop exit does not universally guarantee immediate cleanup in every situation; explicit closure is appropriate when deterministic cleanup is required.
- **D — Correct.** Async generator bodies support asynchronous operations, including await and async with.

**Hint:** Separate the ability to clean up from the guarantee that cleanup happens immediately.

### 10. Concurrency: asyncio.Queue task accounting (Single-select)

A consumer retrieves an item from an asyncio.Queue using await queue.get() and finishes processing it. Which call tells the queue that this retrieved item has been fully processed, allowing queue.join() to account for it?

A. queue.task_done()  
B. queue.get_nowait()  
C. queue.shutdown()  
D. queue.empty()

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Each get() increments the unfinished-task count, and task_done() decrements it when processing is complete. queue.join() waits until that count reaches zero.
- **B — Incorrect.** get_nowait() retrieves another item without waiting; it does not acknowledge the item already processed.
- **C — Incorrect.** shutdown behavior is not the per-item completion acknowledgement required by join().
- **D — Incorrect.** empty() only reports whether the queue currently contains items; it does not update unfinished-task accounting.

**Hint:** The queue tracks retrieval separately from completion of processing.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | data descriptor precedence |
| 2 | A | ExceptionGroup subgroup matching |
| 3 | A | Unicode NFC normalization |
| 4 | A | Vector __round__ |
| 5 | A | pytest collection modification |
| 6 | A, B, C | pytest hook wrappers |
| 7 | True | git check-ignore -v |
| 8 | True | binary search on monotonic predicates |
| 9 | A, B, D | async generator cleanup |
| 10 | A | asyncio.Queue task accounting |

## Completion checklist

- [ ] I can distinguish data descriptors from non-data descriptors.
- [ ] I understand how except* selects matching exceptions from an ExceptionGroup.
- [ ] I can normalize canonically equivalent Unicode strings.
- [ ] I know the method signature used by round().
- [ ] I can identify the pytest hook for modifying collected items.
- [ ] I understand the before/after behavior of pytest hook wrappers.
- [ ] I can diagnose which Git ignore rule matches a path.
- [ ] I can apply binary search to a monotonic predicate.
- [ ] I know how to close an async generator and why deterministic cleanup matters.
- [ ] I understand asyncio.Queue task_done() and join() accounting.
