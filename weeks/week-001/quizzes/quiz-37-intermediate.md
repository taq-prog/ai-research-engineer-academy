# Python Week 001 — Quiz 37 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python object protocols, modules, numeric semantics, pytest, Git attributes, algorithms and concurrency.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python modules: module-level __getattr__ (Single-select)

A module defines a function named __getattr__(name). Under which condition may Python call this function?

A. When an attribute lookup on the module fails to find the requested attribute normally.  
B. Before every successful attribute lookup on the module.  
C. Whenever any local variable is assigned inside a function in that module.  
D. Only when the module is first imported, before its top-level code runs.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** PEP 562 allows a module-level __getattr__ to handle attribute lookups that would otherwise fail, commonly for lazy exports or deprecation handling.
- **B — Incorrect.** It is not a universal interception hook for every successful lookup.
- **C — Incorrect.** Local variable assignment inside a function is unrelated to module attribute lookup.
- **D — Incorrect.** The function is used for missing module attributes after the module has been imported; it is not an import-initialization hook.

**Hint:** This hook is a fallback for unresolved module attributes.

### 2. Python object model: copy protocol (Single-select)

A class needs to customize the behavior of copy.copy(instance). Which special method should it implement?

A. __copy__(self)  
B. __clone__(self)  
C. __shallowcopy__(self)  
D. __duplicate__(self)

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The copy module looks for __copy__ when performing a shallow copy of an object.
- **B — Incorrect.** __clone__ is not the standard copy protocol method.
- **C — Incorrect.** __shallowcopy__ is not the method used by copy.copy().
- **D — Incorrect.** __duplicate__ is not a standard Python data-model hook for copying.

**Hint:** The copy module's customization hook uses the operation's name directly.

### 3. Numeric semantics: Decimal local context (Single-select)

A function needs a temporary Decimal precision of 6 without changing the caller's active decimal context after the function exits. Which approach is appropriate?

A. Use decimal.localcontext() as a context manager and set the precision inside it.  
B. Assign decimal.getcontext().prec = 6 and assume it is automatically restored.  
C. Convert every Decimal to float and set round() to 6 digits.  
D. Set the global locale's numeric formatting option.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** localcontext() provides a temporary context manager whose changes are discarded when the block exits, restoring the prior context.
- **B — Incorrect.** Mutating the active context directly does not automatically restore the previous precision.
- **C — Incorrect.** Converting to float changes the numeric representation and does not configure Decimal arithmetic precision.
- **D — Incorrect.** Locale formatting is unrelated to Decimal arithmetic context precision.

**Hint:** Look for a context manager that temporarily copies and restores the active Decimal context.

### 4. Python typing: overload declarations (Single-select)

A function is decorated with typing.overload several times and then given one ordinary implementation. What is the main purpose of the overload declarations?

A. They describe multiple call signatures for static type checkers; the runtime implementation still handles calls.  
B. They generate separate runtime implementations selected automatically by argument types.  
C. They make Python dispatch the call using method resolution order.  
D. They prevent the function from being called with unannotated values at runtime.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** @overload communicates alternative signatures to static type checkers. The final non-overload implementation provides runtime behavior.
- **B — Incorrect.** @overload does not generate runtime dispatch implementations.
- **C — Incorrect.** Method resolution order applies to attribute lookup in class inheritance, not overload selection.
- **D — Incorrect.** Type annotations and overload declarations do not enforce argument types automatically at runtime.

**Hint:** Separate static analysis information from runtime dispatch behavior.

### 5. pytest: custom test outcome reporting (Single-select)

A pytest plugin wants to add a custom section to a test report for each test phase, such as setup, call or teardown. Which hook is the most directly relevant for modifying the report object after a phase has run?

A. pytest_runtest_makereport(item, call)  
B. pytest_addoption(parser)  
C. pytest_configure(config)  
D. pytest_ignore_collect(collection_path, config)

**Correct answer: A**

**Option explanations:**
- **A — Correct.** pytest_runtest_makereport creates the TestReport for a test phase and can be implemented as a hook wrapper to inspect or modify the report.
- **B — Incorrect.** pytest_addoption registers command-line options.
- **C — Incorrect.** pytest_configure runs during configuration and is not the per-phase report creation hook.
- **D — Incorrect.** pytest_ignore_collect controls whether paths are considered during collection.

**Hint:** Find the hook whose name combines the test-run phase with report creation.

### 6. pytest: fixture finalizer behavior (Multi-select)

A fixture registers cleanup with request.addfinalizer(cleanup). Which statements are correct? Select all that apply.

A. The registered finalizer runs when the fixture's lifetime ends.  
B. Multiple finalizers registered for the same fixture are called in last-in, first-out order.  
C. A finalizer can be registered before the fixture performs the operation that needs cleanup.  
D. Registering a finalizer automatically makes a function-scoped fixture session-scoped.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** Pytest runs registered finalizers as part of tearing down the fixture.
- **B — Correct.** Finalizers for a fixture are executed in reverse registration order, so the most recently registered one runs first.
- **C — Correct.** Registering cleanup before performing a potentially failing setup operation ensures cleanup is available if later setup steps fail.
- **D — Incorrect.** addfinalizer does not change a fixture's declared scope.

**Hint:** Think about teardown order and what happens if fixture setup fails partway through.

### 7. Git: attributes and path behavior (True / False)

The command git check-attr text -- <path> can report the effective value of the text attribute for a path, based on applicable Git attribute rules.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** git check-attr evaluates attribute rules for a path and reports the resulting attribute value, including whether it is set, unset or unspecified.
- **B — Incorrect.** The command is specifically intended to inspect the effective Git attributes applied to paths.

**Hint:** Git attributes are separate from ignore rules; check-attr inspects the former.

### 8. Algorithms: prefix sums for range queries (True / False)

After building a prefix-sum array in O(n) time, the sum of any contiguous range [left, right] can be computed in O(1) time using two prefix values, assuming the prefix array includes a leading zero.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** With prefix[0] = 0 and prefix[k] storing the sum of the first k elements, the inclusive range sum is prefix[right + 1] - prefix[left].
- **B — Incorrect.** The two-prefix subtraction gives constant-time range sums after linear preprocessing.

**Hint:** Subtract the sum before the requested range from the sum through its final element.

### 9. Concurrency: concurrent.futures cancellation (Multi-select)

A program submits tasks to a concurrent.futures.Executor and keeps the returned Future objects. Which statements about Future.cancel() are correct? Select all that apply.

A. cancel() can cancel a task that has not started running.  
B. cancel() normally cannot stop a task that is already running.  
C. cancel() returns True when the task was successfully cancelled.  
D. cancel() guarantees that a running thread is interrupted immediately.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** A pending task can be cancelled before the executor begins running it.
- **B — Correct.** Once execution has started, Future.cancel() cannot normally cancel that running call.
- **C — Correct.** The method returns True if cancellation succeeded and False if the task was already running or completed.
- **D — Incorrect.** Future cancellation is not a mechanism for forcibly interrupting a running thread.

**Hint:** Cancellation of a pending task is different from interrupting code that is already executing.

### 10. Standard library: functools.total_ordering (Single-select)

A class implements __eq__ and __lt__ and is decorated with functools.total_ordering. What does the decorator provide?

A. The other ordering methods that can be derived from the implemented comparison methods.  
B. A hash function guaranteed to be consistent with every possible equality implementation.  
C. Automatic sorting of all instances when they are created.  
D. Runtime validation that comparisons are mathematically transitive.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** total_ordering generates the missing ordering methods from an equality method and one ordering method supplied by the class.
- **B — Incorrect.** It does not generate or guarantee a correct __hash__ implementation.
- **C — Incorrect.** The decorator adds comparison methods; it does not sort objects or change construction.
- **D — Incorrect.** It does not prove or validate mathematical properties of the comparison implementation.

**Hint:** The decorator fills in missing rich comparison methods; it does not change object storage or sorting.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | module-level __getattr__ |
| 2 | A | __copy__ protocol |
| 3 | A | Decimal local context |
| 4 | A | typing.overload |
| 5 | A | pytest_runtest_makereport |
| 6 | A, B, C | pytest finalizer lifecycle |
| 7 | True | git check-attr |
| 8 | True | prefix-sum range queries |
| 9 | A, B, C | Future.cancel() |
| 10 | A | functools.total_ordering |

## Completion checklist

- [ ] I understand when module-level __getattr__ is called.
- [ ] I know how to customize shallow copying.
- [ ] I can temporarily change Decimal precision without leaking the context change.
- [ ] I understand the static purpose of typing.overload.
- [ ] I can identify the pytest hook that creates per-phase reports.
- [ ] I understand fixture finalizer order and setup-failure cleanup.
- [ ] I can inspect effective Git attributes for a path.
- [ ] I can derive constant-time range sums from prefix sums.
- [ ] I understand the limits of Future.cancel().
- [ ] I know what functools.total_ordering generates.
