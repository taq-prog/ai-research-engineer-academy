# Python Week 001 — Quiz 31 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python data model, dataclasses, exceptions, iterators, async programming, Vector class, pytest, Git and algorithms.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Dataclasses: keyword-only fields (Single-select)

A dataclass has several fields that should only be initialized by keyword, while earlier fields should remain positional-or-keyword. Which feature allows a field to mark the following fields as keyword-only?

A. `dataclasses.KW_ONLY`  
B. `dataclasses.InitVar`  
C. `dataclasses.MISSING`  
D. `dataclasses.asdict`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** KW_ONLY is a sentinel type used as the annotation for a pseudo-field. Fields after it are treated as keyword-only in the generated initializer; the pseudo-field itself is otherwise ignored.
- **B — Incorrect.** InitVar defines an initialization-only pseudo-field passed to __post_init__; it does not make subsequent fields keyword-only.
- **C — Incorrect.** MISSING is an internal sentinel used to distinguish omitted defaults from explicit values.
- **D — Incorrect.** asdict converts a dataclass instance into a dictionary; it does not affect constructor parameter kinds.

**Hint:** This is a sentinel annotation placed between ordinary dataclass fields.

### 2. Python exceptions: adding diagnostic notes (Single-select)

A library catches an exception, wants to preserve its original type and traceback, but also attach extra diagnostic context such as a request identifier. Which Python 3.11+ method adds a note to an exception?

A. `Exception.add_note()`  
B. `Exception.with_traceback()`  
C. `Exception.args.append()`  
D. `traceback.add_context()`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** add_note() appends a string note to an exception. Notes are displayed in the standard traceback without replacing the exception or changing its type.
- **B — Incorrect.** with_traceback() associates a traceback object with an exception; it does not add human-readable diagnostic notes.
- **C — Incorrect.** args is generally a tuple and is not the dedicated API for attaching traceback notes.
- **D — Incorrect.** traceback.add_context() is not a standard-library exception API.

**Hint:** Python 3.11 introduced a dedicated method for adding extra text to an exception.

### 3. Iterators: itertools.accumulate with an initial value (Single-select)

What does `itertools.accumulate([2, 3, 4], initial=10)` produce when using its default addition operation?

A. `10, 12, 15, 19`  
B. `12, 15, 19`  
C. `2, 5, 9, 19`  
D. `10, 2, 3, 4`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The initial value is emitted first and then combined cumulatively: 10, 10+2=12, 12+3=15, 15+4=19.
- **B — Incorrect.** This omits the initial value from the output; accumulate emits it when initial is supplied.
- **C — Incorrect.** This starts accumulation from the first input element and incorrectly appends 19 at the end.
- **D — Incorrect.** accumulate does not simply prepend the initial value and then emit the original inputs unchanged.

**Hint:** With initial supplied, the first output is the initial value itself.

### 4. Vector class: complex-number conversion (Single-select)

A custom numeric Vector class wants to support explicit conversion using `complex(vector)`. Which special method corresponds to this conversion protocol?

A. `__complex__`  
B. `__float__`  
C. `__number__`  
D. `__coerce__`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** __complex__ is called by complex() to obtain a complex-number representation of an object.
- **B — Incorrect.** __float__ supports conversion with float(), not complex().
- **C — Incorrect.** __number__ is not a standard Python data-model method.
- **D — Incorrect.** __coerce__ was part of Python 2's numeric coercion model and is not the Python 3 conversion protocol.

**Hint:** The conversion function and special method share the same numeric type name.

### 5. pytest: identifying slow tests (Single-select)

A test suite is unexpectedly slow. Which pytest command-line option reports the slowest test durations after the run?

A. `--durations=10`  
B. `--maxfail=10`  
C. `--collect-only`  
D. `--failed-first`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** --durations=N reports the N slowest test durations; for example, --durations=10 reports the ten slowest tests.
- **B — Incorrect.** --maxfail stops the run after a specified number of failures; it does not rank tests by duration.
- **C — Incorrect.** --collect-only performs test collection without running the tests.
- **D — Incorrect.** --failed-first runs tests that failed in the previous run before other tests; it does not report the slowest durations.

**Hint:** The option name explicitly refers to test durations.

### 6. asyncio: shielding an inner task from cancellation (Multi-select)

An outer coroutine awaits an inner task using `await asyncio.shield(inner_task)`. Which statements are correct? Select all that apply.

A. If the outer task is cancelled, the await of shield can raise CancelledError in the outer task.  
B. Cancellation of the outer task is not automatically forwarded to the inner task protected by shield.  
C. shield guarantees that the inner task can never be cancelled by any means.  
D. The inner task may continue running after the outer task has received cancellation.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** shield protects the inner awaitable from cancellation propagation, but the caller still receives CancelledError when the caller itself is cancelled.
- **B — Correct.** The cancellation request affects the outer task; shield prevents that cancellation from being passed through to the protected inner task.
- **C — Incorrect.** The inner task can still be cancelled directly or by another cancellation path. shield is not absolute immunity from cancellation.
- **D — Correct.** Since cancellation is not forwarded to the inner task, it can continue running even after the outer task has been cancelled.

**Hint:** Shield changes cancellation propagation; it does not suppress cancellation of the caller.

### 7. Git: sparse checkout (True / False)

Git sparse checkout can configure a working tree to populate only selected paths from a repository, which is useful when a repository contains many directories that a developer does not need locally.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Sparse checkout limits which tracked paths are populated in the working tree according to configured patterns. It can reduce working-tree size for large repositories.
- **B — Incorrect.** Sparse checkout is specifically designed to let a working tree contain a selected subset of repository paths.

**Hint:** The feature name describes checking out a subset rather than every tracked path.

### 8. Algorithms: breadth-first search with an adjacency list (True / False)

For a graph represented by an adjacency list, breadth-first search that visits each vertex at most once and scans each adjacency list once has time complexity O(V + E), where V is the number of vertices and E is the number of edges.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Each vertex is enqueued and processed at most once, and each edge is examined a constant number of times in the usual adjacency-list representation, giving O(V + E).
- **B — Incorrect.** O(V + E) is the standard BFS time bound for adjacency-list graphs; an adjacency matrix has a different scanning cost.

**Hint:** Count the work for visiting vertices and scanning all adjacency entries separately.

### 9. Python introspection: inspect.Parameter kinds (Multi-select)

A tool uses `inspect.signature(func)` to validate how a callable may be invoked. Which parameter kinds are defined by `inspect.Parameter`? Select all that apply.

A. `POSITIONAL_ONLY`  
B. `KEYWORD_ONLY`  
C. `POSITIONAL_OR_KEYWORD`  
D. `ASYNC_ONLY`

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** POSITIONAL_ONLY represents parameters that must be supplied positionally.
- **B — Correct.** KEYWORD_ONLY represents parameters that must be supplied by keyword.
- **C — Correct.** POSITIONAL_OR_KEYWORD represents parameters that can be supplied either positionally or by keyword.
- **D — Incorrect.** ASYNC_ONLY is not one of inspect.Parameter's parameter-kind constants. Async functions still have ordinary parameter kinds.

**Hint:** These constants describe how an argument may be passed, not whether the function is asynchronous.

### 10. Collections: collections.ChainMap lookup behavior (Single-select)

A configuration system creates `ChainMap(cli_options, environment, defaults)`. If the same key exists in multiple mappings, which value does lookup return?

A. The value from the first mapping containing the key.  
B. The value from the last mapping containing the key.  
C. A list containing all values for that key.  
D. A KeyError is always raised for duplicate keys.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** ChainMap searches its underlying mappings in order and returns the first matching value. Earlier mappings therefore take precedence.
- **B — Incorrect.** Later mappings act as fallbacks; they do not override an earlier match.
- **C — Incorrect.** ChainMap provides a layered lookup view, not aggregation of values.
- **D — Incorrect.** Duplicate keys are allowed. Lookup simply returns the first matching value.

**Hint:** Think of the mappings as priority layers: command-line values usually override environment and defaults.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | dataclasses.KW_ONLY |
| 2 | A | Exception.add_note |
| 3 | A | itertools.accumulate(initial=...) |
| 4 | A | Vector __complex__ |
| 5 | A | pytest --durations |
| 6 | A, B, D | asyncio.shield |
| 7 | True | Git sparse checkout |
| 8 | True | BFS complexity |
| 9 | A, B, C | inspect.Parameter kinds |
| 10 | A | collections.ChainMap |

## Completion checklist

- [ ] I can make selected dataclass fields keyword-only with KW_ONLY.
- [ ] I know how to attach diagnostic notes to exceptions in Python 3.11+.
- [ ] I understand how accumulate(initial=...) affects the output sequence.
- [ ] I know which special method implements complex() conversion.
- [ ] I can identify slow tests with pytest --durations.
- [ ] I understand what asyncio.shield protects and what it does not protect.
- [ ] I can explain when Git sparse checkout is useful.
- [ ] I can derive BFS complexity for an adjacency-list graph.
- [ ] I can recognize inspect.Parameter kinds.
- [ ] I understand lookup precedence in collections.ChainMap.
