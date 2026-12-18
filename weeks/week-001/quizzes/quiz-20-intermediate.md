# Python Week 001 — Quiz 20 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python descriptors: __set_name__ (Single-select)

A descriptor defines `__set_name__(self, owner, name)`. When does Python normally call this method?

A. Every time an instance reads the descriptor attribute.  
B. When the owner class is created, passing the owner class and the attribute's assigned name.  
C. Every time the descriptor receives a value through assignment.  
D. Only when the descriptor is inherited by a subclass.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Attribute reads are handled by descriptor lookup methods such as __get__, not by __set_name__.
- **B — Correct.** During class creation, Python calls __set_name__ on descriptors found in the class namespace, providing the owning class and attribute name.
- **C — Incorrect.** Assignment behavior is handled by __set__ when the descriptor implements it.
- **D — Incorrect.** The normal automatic call happens when the class containing the descriptor is created; inheritance itself is not the defining trigger.

**Hint:** Think about what information a descriptor may need to learn once its class attribute name is known.

### 2. Python semantics: contextvars and async tasks (Single-select)

Why is `contextvars.ContextVar` often preferable to a module-level global variable for request-specific data in asynchronous code?

A. Each asyncio task can have its own context value, avoiding accidental sharing through one global variable.  
B. ContextVar automatically makes every operation thread-safe and lock-free.  
C. ContextVar stores values permanently across all requests.  
D. ContextVar prevents coroutine cancellation.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Context variables are designed to maintain context-local state across asynchronous execution, so concurrent tasks can observe different values.
- **B — Incorrect.** ContextVar provides context-local semantics; it is not a general guarantee that arbitrary operations are thread-safe or lock-free.
- **C — Incorrect.** Context values are associated with execution contexts and can be changed/reset; they are not permanent global storage.
- **D — Incorrect.** ContextVar does not alter asyncio cancellation behavior.

**Hint:** Focus on isolating values between concurrent tasks rather than sharing one process-wide variable.

### 3. Python async: blocking the event loop (Single-select)

An async function calls `time.sleep(2)` directly. What is the main problem?

A. time.sleep automatically yields control to the asyncio event loop.  
B. It blocks the event-loop thread, preventing other tasks on that loop from running during the sleep.  
C. It converts the coroutine into a synchronous function permanently.  
D. It cancels every other task in the event loop.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** time.sleep blocks the calling thread; it does not cooperate with asyncio scheduling.
- **B — Correct.** While the event-loop thread is blocked, the loop cannot run other tasks. In asynchronous code, use `await asyncio.sleep(2)` when an asynchronous delay is intended.
- **C — Incorrect.** The function remains a coroutine function; the blocking call only affects its runtime behavior.
- **D — Incorrect.** Other tasks are delayed, not automatically cancelled.

**Hint:** Distinguish a blocking thread sleep from an awaitable sleep that suspends only the current task.

### 4. Vector class: scalar multiplication and reflected operations (Single-select)

A Vector implements `__mul__(self, scalar)` so that `vector * 3` works. Which additional method is normally needed to support `3 * vector` when the left operand's multiplication does not handle the Vector?

A. `__imul__`  
B. `__rmul__`  
C. `__matmul__`  
D. `__contains__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __imul__ supports in-place multiplication such as `vector *= 3`; it does not define the reflected operation for an integer on the left.
- **B — Correct.** __rmul__ is the reflected multiplication hook Python may try when the left operand cannot perform the operation with the right operand.
- **C — Incorrect.** __matmul__ implements the @ operator, commonly used for matrix multiplication or dot-product-like operations.
- **D — Incorrect.** __contains__ implements membership testing with in.

**Hint:** The method name begins with "r" because the Vector is the right-hand operand.

### 5. pytest: capturing log records (Single-select)

A test needs to assert that a warning-level log record was emitted and inspect its message. Which pytest fixture is designed for this?

A. `capsys`  
B. `caplog`  
C. `tmp_path`  
D. `monkeypatch`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** capsys captures writes to standard output and standard error, not structured logging records.
- **B — Correct.** caplog captures log records and exposes information such as their levels and messages for assertions.
- **C — Incorrect.** tmp_path provides a temporary filesystem directory.
- **D — Incorrect.** monkeypatch temporarily changes attributes, environment variables, mappings, or the working directory.

**Hint:** Select the fixture whose name refers directly to logging.

### 6. pytest: monkeypatching attributes (Multi-select)

Which statements about pytest's `monkeypatch.setattr` are correct? Select all that apply.

A. It can temporarily replace an attribute on an object or module.  
B. By default, it checks that the target attribute exists before replacing it.  
C. Its changes are automatically undone by the fixture after the test or fixture scope finishes.  
D. It permanently edits the source file containing the patched function.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** set­attr can replace a function, method, constant, or other attribute during a test.
- **B — Correct.** The default `raising=True` behavior raises an error if the attribute does not already exist; `raising=False` allows adding it.
- **C — Correct.** pytest's monkeypatch fixture tracks modifications and restores them when its scope is finalized.
- **D — Incorrect.** monkeypatch changes runtime objects; it does not rewrite source files on disk.

**Hint:** Remember the default raising behavior and automatic cleanup provided by the fixture.

### 7. Git workflow: previewing destructive cleanup (True / False)

Running `git clean -nd` previews which untracked directories and files would be removed, without deleting them.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** The `-n` option is a dry run, and `-d` includes untracked directories in the preview.
- **B — Incorrect.** The command does not perform the cleanup because it is explicitly running in dry-run mode.

**Hint:** The `-n` flag means "do not actually perform the operation."

### 8. Big O: choosing a queue data structure (Single-select)

A program repeatedly appends items to the right side of a queue and removes items from the left. Which standard-library data structure provides approximately O(1) append and popleft operations?

A. A Python list using append and pop(0).  
B. collections.deque using append and popleft.  
C. A sorted list using bisect.insort and pop(0).  
D. A tuple using concatenation and slicing.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** list.append is amortized O(1), but pop(0) shifts the remaining elements and costs O(n).
- **B — Correct.** collections.deque is designed for efficient operations at both ends; append and popleft are approximately O(1).
- **C — Incorrect.** Maintaining sorted order with insertion can require O(n) element movement, and front removal from a list is also O(n).
- **D — Incorrect.** Tuples are immutable, so repeated concatenation and slicing create new tuples and copy references.

**Hint:** Choose a container optimized for operations at both ends, not just at the right end.

### 9. Two Sum: returning all unique value pairs (Multi-select)

A function is specified to return all unique value pairs that sum to a target, rather than a single pair of indices. The input may contain duplicate values, and output pairs should not be repeated in reverse order. Which design choices help satisfy this contract? Select all that apply.

A. Normalize each pair into a consistent order before adding it to a set of results.  
B. Use a set of result pairs to remove duplicate value-pair outputs.  
C. Return immediately after finding the first valid pair.  
D. Define explicitly whether pairs represent values or original indices, because these are different API contracts.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** A consistent representation such as `(min(x, y), max(x, y))` prevents both `(x, y)` and `(y, x)` from appearing as separate results.
- **B — Correct.** A set can deduplicate normalized pairs when the output contract is about unique value pairs.
- **C — Incorrect.** An immediate return implements a one-pair contract, not a requirement to collect all unique pairs.
- **D — Correct.** Returning unique value pairs is not the same as returning all matching original index pairs; the API must state which is required.

**Hint:** Separate pair discovery, pair normalization, deduplication, and the meaning of the returned elements.

### 10. Debugging: asyncio task groups (True / False)

In Python's `asyncio.TaskGroup`, leaving the context manager normally waits for its child tasks to finish; if a child task fails with an exception, the task group cancels remaining tasks and reports the failure when the group exits.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** TaskGroup provides structured concurrency: child tasks are scoped to the context, and failures trigger cancellation of remaining tasks followed by exception reporting at exit.
- **B — Incorrect.** The described behavior is the central failure-handling model of asyncio.TaskGroup.

**Hint:** Think about the lifetime boundary established by the async with block and how sibling tasks are handled after a failure.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Descriptor __set_name__ |
| 2 | A | ContextVar and async task isolation |
| 3 | B | Blocking the asyncio event loop |
| 4 | B | Vector reflected multiplication |
| 5 | B | pytest caplog |
| 6 | A, B, C | pytest monkeypatch.setattr |
| 7 | True | Git clean dry run |
| 8 | B | deque queue complexity |
| 9 | A, B, D | Two Sum all unique value pairs |
| 10 | True | asyncio.TaskGroup failure handling |

## Completion checklist

- [ ] I understand when Python invokes a descriptor's __set_name__ method.
- [ ] I can explain why ContextVar is useful for task-local state.
- [ ] I know why time.sleep blocks an asyncio event loop.
- [ ] I can support scalar multiplication with the Vector on either side.
- [ ] I can inspect emitted log records with pytest caplog.
- [ ] I understand monkeypatch.setattr defaults and automatic restoration.
- [ ] I can preview Git cleanup safely with git clean -nd.
- [ ] I can choose deque for efficient queue operations at both ends.
- [ ] I can distinguish a Two Sum single-pair contract from an all-unique-value-pairs contract.
- [ ] I understand TaskGroup's child-task lifetime and failure behavior.
