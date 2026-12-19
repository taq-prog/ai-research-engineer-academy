# Python Week 001 — Quiz 34 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** introspection, context variables, memory views, dataclasses, pytest collection, Git index flags, greedy algorithms, concurrency and weak references.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Introspection: inspect.Signature.bind (Single-select)

A framework receives a callable and a dictionary of arguments. It wants to validate that the arguments satisfy the callable's signature before invoking it. Which operation performs signature-aware argument binding and raises TypeError for invalid arguments?

A. inspect.signature(func).bind(**arguments)  
B. inspect.getsource(func).bind(**arguments)  
C. func.__dict__.validate(arguments)  
D. typing.get_type_hints(func).bind(**arguments)

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Signature.bind() maps supplied positional and keyword arguments to parameters and raises TypeError when the call does not match the signature.
- **B — Incorrect.** inspect.getsource() retrieves source text; the returned string has no argument-binding API.
- **C — Incorrect.** A function's __dict__ stores arbitrary attributes, not a standard callable signature validator.
- **D — Incorrect.** get_type_hints() resolves annotations. It does not bind a proposed call to the function's parameter structure.

**Hint:** First obtain a Signature, then ask it to bind the proposed call arguments.

### 2. Context variables: resetting a value (Single-select)

An asynchronous request handler temporarily sets a ContextVar and must restore the previous value when the operation finishes, including when an exception occurs. Which pattern is correct?

A. Save the token returned by var.set(value) and later call var.reset(token) in a finally block.  
B. Call var.clear() in the finally block.  
C. Assign None to the variable's default attribute.  
D. Call contextvars.copy_context().clear().

**Correct answer: A**

**Option explanations:**
- **A — Correct.** set() returns a token representing the previous context state. reset(token) restores that state, and finally ensures restoration on both normal and exceptional exits.
- **B — Incorrect.** ContextVar has no clear() method.
- **C — Incorrect.** A ContextVar's default is not a mutable per-request state slot and is not changed this way.
- **D — Incorrect.** copy_context() returns a copied Context; Context does not provide this clear() operation, and changing a copy would not restore the current context.

**Hint:** The return value of set() exists specifically to support restoring the previous context state.

### 3. Buffer protocol: read-only memoryview (Single-select)

Given a mutable bytearray named data, a program creates view = memoryview(data).toreadonly(). Which statement is correct?

A. Writes through view are rejected, but changes made directly to data can still be visible through view.  
B. The underlying data is copied, so later changes to it cannot be visible through view.  
C. Both data and view become immutable.  
D. view is converted into an independent bytes object.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** toreadonly() creates a read-only view of the same underlying buffer. The view cannot write, but it can reflect mutations made through another writable reference.
- **B — Incorrect.** A memoryview is a view, not an automatic copy of the underlying data.
- **C — Incorrect.** Making one view read-only does not change the mutability of the original bytearray.
- **D — Incorrect.** A memoryview remains a view; converting it to independent bytes would require an explicit conversion such as bytes(view).

**Hint:** Read-only describes the access rights of this view, not the mutability of the exporter.

### 4. Dataclasses: slots and instance attributes (Single-select)

A dataclass is declared with @dataclass(slots=True) and has fields x and y. What is the main effect of this option for ordinary instances?

A. Instances use generated slots for declared fields and normally cannot accept arbitrary new instance attributes.  
B. All field values become class variables shared by every instance.  
C. The dataclass becomes frozen, so existing fields cannot be reassigned.  
D. The class automatically becomes weak-referenceable on every supported Python version and configuration.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** slots=True asks dataclasses to create a slotted class, restricting ordinary per-instance attribute storage to declared slots unless other mechanisms provide a dictionary.
- **B — Incorrect.** Dataclass fields remain per-instance fields; slots do not turn them into shared class variables.
- **C — Incorrect.** Immutability is controlled by frozen=True, not slots=True.
- **D — Incorrect.** Weak-reference support has separate considerations, including the weakref_slot option in supported Python versions; it is not universally implied by slots=True.

**Hint:** Separate memory/layout restrictions from frozen-instance semantics.

### 5. pytest: excluding paths from collection (Single-select)

A project has a directory containing generated Python files that should not be considered during pytest test discovery. Which configuration option is intended to exclude paths from collection?

A. norecursedirs  
B. filterwarnings  
C. addopts  
D. testpaths

**Correct answer: A**

**Option explanations:**
- **A — Correct.** norecursedirs specifies directory patterns that pytest should not recurse into during collection.
- **B — Incorrect.** filterwarnings configures warning filters; it does not exclude directories from test discovery.
- **C — Incorrect.** addopts supplies default command-line options. It could pass a collection-related option, but it is not the directory-pattern setting asked for.
- **D — Incorrect.** testpaths specifies where pytest should look by default, rather than naming directories to skip during recursion.

**Hint:** Look for the configuration name that literally means directories pytest must not recurse into.

### 6. pytest: collection-time deselection (Multi-select)

A plugin implements pytest_collection_modifyitems and removes selected items from the items list. Which statements are correct? Select all that apply.

A. Items removed from the list are deselected and will not run as tests in that session.  
B. The hook can inspect collected test items and reorder them.  
C. A plugin should use the pytest_deselected hook when it needs to report items it removed.  
D. Removing an item from the list permanently deletes its test function from the source file.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** The hook receives the collected items list; items removed from it are no longer part of the execution list.
- **B — Correct.** The hook is designed to let plugins modify the collected item list, including filtering and reordering.
- **C — Correct.** pytest_deselected(items) is the reporting hook for items deselected during collection modification.
- **D — Incorrect.** Collection changes affect the current pytest session; they do not modify or delete source code.

**Hint:** Think of this as changing pytest's in-memory collection, not changing files on disk.

### 7. Git: skip-worktree index bit (True / False)

The command git update-index --skip-worktree <path> marks an index entry so Git can avoid updating that path in the working tree in relevant operations. It is commonly used when a user wants to keep a local working-tree variation of a tracked file without routinely having Git update it.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** The skip-worktree bit is an index flag that tells Git to avoid writing the path when reasonably possible, often used in workflows involving locally customized tracked files.
- **B — Incorrect.** The statement describes the purpose of the skip-worktree bit. It is not a general ignore rule and does not untrack the file.

**Hint:** This is an index flag, not the same thing as adding a path to .gitignore.

### 8. Greedy algorithms: interval scheduling (True / False)

For the unweighted interval scheduling problem—selecting the maximum number of mutually non-overlapping intervals—a greedy strategy that repeatedly chooses the compatible interval with the earliest finishing time is optimal.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Choosing the compatible interval that finishes earliest leaves at least as much remaining time as any alternative first choice, which supports the standard exchange-argument proof of optimality.
- **B — Incorrect.** Earliest-start-time or shortest-duration rules are not generally optimal, but earliest-finish-time is optimal for the unweighted maximum-cardinality version of this problem.

**Hint:** The goal is to leave the largest possible remaining time window for subsequent intervals.

### 9. Concurrency: concurrent.futures.as_completed (Multi-select)

A program submits several futures to an executor and wants to process each result as soon as its future completes. Which statements about concurrent.futures.as_completed() are correct? Select all that apply.

A. It yields futures as they complete, rather than preserving the original submission order.  
B. Futures that are already complete when the function is called can be yielded immediately.  
C. Calling future.result() on a yielded future retrieves its result or re-raises its exception.  
D. It automatically cancels every future that has not completed when iteration begins.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** as_completed() produces an iterator that yields futures in completion order, not input order.
- **B — Correct.** Futures already completed or cancelled before the call are included and can be yielded without waiting.
- **C — Correct.** result() returns the computed value, or raises the exception stored by the future.
- **D — Incorrect.** as_completed() does not cancel pending work; cancellation must be requested separately and may not succeed once execution has begun.

**Hint:** The function changes the order in which you receive future objects; it does not manage cancellation policy.

### 10. Weak references: weakref.finalize (Single-select)

A library wants to register a cleanup callback that runs when a particular object is garbage-collected, without keeping that object alive solely because of the registration. Which standard-library API is intended for this?

A. weakref.finalize(obj, cleanup, resource_id)  
B. atexit.register(cleanup, obj)  
C. weakref.ref(obj, keep_alive=True)  
D. gc.disable(obj)

**Correct answer: A**

**Option explanations:**
- **A — Correct.** weakref.finalize() registers a callback associated with the object's finalization without the finalizer itself strongly retaining the target object.
- **B — Incorrect.** atexit.register() schedules a callback for interpreter shutdown and passing obj as an argument strongly retains that object until shutdown.
- **C — Incorrect.** weakref.ref() creates a weak reference; it has no keep_alive parameter and does not provide this finalizer interface.
- **D — Incorrect.** gc.disable() controls cyclic garbage collection globally and does not accept an object for per-instance cleanup.

**Hint:** Look for the weak-reference helper whose name explicitly describes a finalization callback.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | inspect.Signature.bind |
| 2 | A | ContextVar token reset |
| 3 | A | read-only memoryview |
| 4 | A | dataclass slots |
| 5 | A | pytest norecursedirs |
| 6 | A, B, C | pytest collection modification |
| 7 | True | Git skip-worktree |
| 8 | True | interval scheduling |
| 9 | A, B, C | concurrent.futures.as_completed |
| 10 | A | weakref.finalize |

## Completion checklist

- [ ] I can validate a proposed call using inspect.Signature.bind().
- [ ] I can restore a ContextVar's previous value using its token.
- [ ] I understand the difference between a read-only view and immutable underlying data.
- [ ] I can explain what dataclass(slots=True) does and does not guarantee.
- [ ] I know how to exclude directories from pytest collection.
- [ ] I understand collection-time deselection and its reporting hook.
- [ ] I can distinguish Git's skip-worktree bit from ignore rules.
- [ ] I can explain why earliest-finish-time is optimal for unweighted interval scheduling.
- [ ] I can consume futures in completion order and handle their results.
- [ ] I know when weakref.finalize() is useful.
