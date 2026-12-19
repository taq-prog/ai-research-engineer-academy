# Python Week 001 — Quiz 32 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python standard library, decorators, pathlib, Vector class, pytest internals, Git submodules, graph algorithms, multiprocessing and iterators.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python context managers: contextlib.suppress (Single-select)

A cleanup routine should ignore a missing file but allow permission errors and other unexpected failures to propagate. Which standard-library construct expresses this narrowly?

A. `contextlib.suppress(FileNotFoundError)`  
B. `contextlib.ExitStack()`  
C. `contextlib.redirect_stderr()`  
D. `contextlib.nullcontext()`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** suppress(ExceptionType) ignores only exceptions matching the supplied type(s), including subclasses. Other exceptions continue propagating.
- **B — Incorrect.** ExitStack manages a dynamic collection of context managers and cleanup callbacks; it does not by itself select an exception type to ignore.
- **C — Incorrect.** redirect_stderr changes where standard error is written; it does not suppress exceptions.
- **D — Incorrect.** nullcontext provides a context manager that does no additional management, useful when an optional context manager is absent.

**Hint:** Choose the context manager whose purpose is explicitly to suppress selected exception types.

### 2. Python decorators: functools.wraps and introspection (Single-select)

A decorator returns an inner wrapper function. The team wants tools such as `inspect.signature()` and help output to identify the original callable rather than the wrapper. Which practice is most appropriate?

A. Apply `@functools.wraps(original_function)` to the wrapper.  
B. Rename the wrapper variable to the original function's name.  
C. Set `wrapper.__call__ = original_function`.  
D. Add the original function to the module's `__all__`.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** functools.wraps delegates to update_wrapper, copying relevant metadata and setting `__wrapped__`. Introspection tools can follow that link to the wrapped callable.
- **B — Incorrect.** Changing a local variable name does not preserve the original callable's metadata or establish an introspection link.
- **C — Incorrect.** Assigning __call__ this way is not the standard mechanism for preserving decorated-function metadata and signature information.
- **D — Incorrect.** __all__ controls names exported by wildcard imports; it does not affect decorator introspection.

**Hint:** Look for the decorator helper that preserves metadata and exposes the original callable through `__wrapped__`.

### 3. pathlib: checking lexical path containment (Single-select)

A program receives two `Path` objects and needs to check whether one path is lexically relative to another. It should not resolve symlinks or access the filesystem as part of this check. Which method is designed for this?

A. `Path.is_relative_to()`  
B. `Path.samefile()`  
C. `Path.resolve()`  
D. `Path.stat()`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** is_relative_to() checks whether a path is lexically relative to another path. It does not access the filesystem or resolve symlinks.
- **B — Incorrect.** samefile() checks whether two paths refer to the same filesystem object and requires filesystem access.
- **C — Incorrect.** resolve() makes a path absolute and resolves symlinks where possible; that is specifically more than a lexical containment check.
- **D — Incorrect.** stat() queries filesystem metadata and does not answer lexical path containment.

**Hint:** The method name directly describes whether a path is relative to another path.

### 4. Vector class: explicit bytes conversion (Single-select)

A custom Vector type wants to define its own byte representation so that callers can write `bytes(vector)`. Which special method implements this conversion protocol?

A. `__bytes__`  
B. `__buffer__`  
C. `__bytearray__`  
D. `__repr_bytes__`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** bytes(obj) calls the object's __bytes__() method when it is defined, allowing the type to provide its byte representation.
- **B — Incorrect.** Python's buffer protocol is exposed through a different set of mechanisms; __buffer__ is not the general bytes-conversion special method.
- **C — Incorrect.** __bytearray__ is not a standard special method for bytes(value) conversion.
- **D — Incorrect.** __repr_bytes__ is not part of Python's data model.

**Hint:** The conversion function is `bytes()`; the corresponding special method uses the same type name.

### 5. pytest: displaying fixture lifecycle (Single-select)

A test suite uses nested fixtures, and a developer wants to see when fixtures are set up and torn down while tests run. Which pytest option is intended for this diagnostic output?

A. `--setup-show`  
B. `--collect-only`  
C. `--trace-config`  
D. `--disable-warnings`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** --setup-show displays setup and teardown activity for fixtures, helping diagnose fixture scope and lifecycle behavior.
- **B — Incorrect.** --collect-only lists collected tests without executing them; it does not show fixture setup and teardown during test execution.
- **C — Incorrect.** --trace-config reports plugin and configuration loading information.
- **D — Incorrect.** --disable-warnings suppresses warning summaries; it does not display fixture lifecycle.

**Hint:** The option name refers to showing setup activity.

### 6. pytest hooks: pytest_runtest_makereport (Multi-select)

A plugin implements the `pytest_runtest_makereport(item, call)` hook to collect information about test outcomes. Which statements are correct? Select all that apply.

A. The hook is called for the setup, call and teardown phases of a test when those phases occur.  
B. The returned report object exposes fields such as `when` and `outcome`.  
C. The `call` argument provides information about the phase execution, including its result or exception.  
D. The hook is called only once after the entire test, regardless of its phases.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** pytest creates a report for each applicable test phase: setup, call and teardown.
- **B — Correct.** The TestReport includes the phase name in `when` and the result category in `outcome`, among other information.
- **C — Correct.** The CallInfo argument describes the phase execution and carries information such as the result or captured exception.
- **D — Incorrect.** The hook is phase-oriented, so it can be invoked multiple times for one test item.

**Hint:** A pytest test has distinct lifecycle phases; the hook name refers to creating a report for a test run phase.

### 7. Git: initializing nested submodules (Single-select)

A repository contains submodules, and some of those submodules contain their own submodules. After cloning the parent repository, which command initializes and checks out the recorded submodule revisions recursively?

A. `git submodule update --init --recursive`  
B. `git submodule status --recursive`  
C. `git fetch --all --prune`  
D. `git checkout --recurse-submodules`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** --init initializes submodules that have not yet been initialized, --recursive applies the operation to nested submodules, and update checks out the revisions recorded by the superproject.
- **B — Incorrect.** status reports submodule state; it does not initialize or update them.
- **C — Incorrect.** fetch downloads remote refs but does not initialize and check out the recorded submodule revisions.
- **D — Incorrect.** This is not the standard command for initializing and updating submodules after cloning.

**Hint:** Combine the submodule update operation with both initialization and recursive traversal flags.

### 8. Graph algorithms: topological sorting (True / False)

For a directed acyclic graph represented with adjacency lists, Kahn's topological-sorting algorithm can run in O(V + E) time by processing each vertex and edge a constant number of times.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Kahn's algorithm computes indegrees, places zero-indegree vertices in a queue, and processes outgoing edges as vertices are removed. With adjacency lists, the total work is O(V + E).
- **B — Incorrect.** The algorithm does not need to compare every pair of vertices; it processes vertices and adjacency entries, giving the stated linear bound.

**Hint:** Count the indegree initialization and the total number of outgoing-edge updates.

### 9. multiprocessing: safe process creation with the spawn start method (Multi-select)

A Python application must work on platforms where multiprocessing uses the `spawn` start method. Which practices help make process creation safe and portable? Select all that apply.

A. Put process-starting code behind an `if __name__ == "__main__":` guard.  
B. Define worker functions at module scope so they can be imported by child processes.  
C. Ensure objects passed as process targets or arguments can be pickled when required by the start method.  
D. Start new processes unconditionally at module import time so each child repeats the setup.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** Under spawn, a child starts a fresh interpreter and imports the main module. The guard prevents the module's top-level application entry point from recursively starting more processes.
- **B — Correct.** Module-level functions are importable by qualified name and are suitable process targets; locally defined functions are generally not picklable.
- **C — Correct.** Spawn transfers process targets and arguments through serialization, so they must satisfy the relevant pickling requirements.
- **D — Incorrect.** Unconditional process creation during import can recursively create child processes and lead to failures or runaway process creation.

**Hint:** A spawned child imports the main module in a fresh interpreter; consider what should and should not happen during import.

### 10. Iterators: itertools.batched (Single-select)

In Python 3.12+, what does `itertools.batched(data, 3)` do?

A. Lazily yields tuples containing up to three consecutive items from the input iterable.  
B. Splits the iterable into exactly three equally sized lists.  
C. Yields every overlapping window of three items, advancing by one item each time.  
D. Sorts the input and yields groups of three equal values.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** batched() lazily consumes an iterable and yields tuples of up to n items; the final tuple may contain fewer than n items.
- **B — Incorrect.** The argument n is the maximum batch size, not the number of batches, and batches are tuples rather than lists.
- **C — Incorrect.** Overlapping sliding windows are a different operation; batched consumes non-overlapping consecutive groups.
- **D — Incorrect.** batched preserves input order and does not sort or group equal values.

**Hint:** Think of consuming an iterable in consecutive, non-overlapping chunks of a maximum size.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | contextlib.suppress |
| 2 | A | functools.wraps |
| 3 | A | pathlib.Path.is_relative_to |
| 4 | A | Vector __bytes__ |
| 5 | A | pytest --setup-show |
| 6 | A, B, C | pytest_runtest_makereport |
| 7 | A | Git submodule update |
| 8 | True | Topological sort complexity |
| 9 | A, B, C | multiprocessing spawn |
| 10 | A | itertools.batched |

## Completion checklist

- [ ] I can suppress only the expected exception types with contextlib.suppress.
- [ ] I understand how functools.wraps preserves metadata and exposes __wrapped__.
- [ ] I can distinguish lexical path checks from filesystem resolution.
- [ ] I know how to implement bytes(vector) with __bytes__.
- [ ] I can inspect fixture setup and teardown with pytest --setup-show.
- [ ] I understand the phases and report data exposed by pytest_runtest_makereport.
- [ ] I can initialize nested Git submodules at their recorded revisions.
- [ ] I can derive O(V + E) complexity for Kahn's topological sort.
- [ ] I know why multiprocessing spawn requires an import-safe main module.
- [ ] I can use itertools.batched to consume an iterable in non-overlapping chunks.
