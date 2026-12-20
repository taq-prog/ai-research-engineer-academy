# Python Week 001 — Quiz 39 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python object protocols, context management, standard-library utilities, pytest hooks, Git metadata, algorithms, randomness and concurrency.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python object protocol: __reduce_ex__ (Single-select)

A class customizes how its instances are serialized with pickle. Which statement best describes the relationship between __reduce_ex__(protocol) and __reduce__()?

A. Pickle prefers __reduce_ex__(protocol) when available, allowing the implementation to account for the requested pickle protocol.  
B. __reduce_ex__ is called only when unpickling, never when pickling.  
C. __reduce__ always overrides __reduce_ex__, regardless of the pickle protocol.  
D. __reduce_ex__ converts an object to JSON before pickling.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The pickle machinery uses the reduction protocol; __reduce_ex__ receives the protocol version and is preferred when implemented, so an object can provide protocol-aware reduction behavior.
- **B — Incorrect.** Reduction methods describe how an object is reduced during pickling; unpickling reconstructs it from the resulting reduction data.
- **C — Incorrect.** The protocol-aware __reduce_ex__ method takes precedence when available.
- **D — Incorrect.** Pickle and JSON are separate serialization systems. __reduce_ex__ does not perform JSON conversion.

**Hint:** Notice that one method receives the pickle protocol number.

### 2. Python context management: contextlib.aclosing (Single-select)

An async generator owns a resource and a consumer may stop iterating early with break. Which approach ensures that the generator's aclose() method is called when the consumer leaves the block?

A. Use contextlib.aclosing(generator) in an async with statement.  
B. Wrap the generator in itertools.islice().  
C. Call gc.collect() after the loop.  
D. Use contextlib.redirect_stdout() around the loop.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** aclosing provides an async context manager that awaits the object's aclose() method on exit, including when iteration ends early.
- **B — Incorrect.** islice limits iteration but does not provide async-generator cleanup.
- **C — Incorrect.** Garbage collection is not a deterministic resource-management strategy and does not replace explicitly awaiting aclose().
- **D — Incorrect.** redirect_stdout changes standard-output routing; it has no async-generator cleanup behavior.

**Hint:** Look for the context manager designed around an object's asynchronous close method.

### 3. Python numeric protocol: operator.index (Single-select)

A function accepts values that represent exact integer indices, such as integers and custom objects implementing the integer-index protocol. It must reject floats rather than silently truncate them. Which operation is appropriate?

A. operator.index(value)  
B. int(value)  
C. round(value)  
D. math.floor(value)

**Correct answer: A**

**Option explanations:**
- **A — Correct.** operator.index() invokes the __index__ protocol and is intended for exact integer-like values, such as sequence indices.
- **B — Incorrect.** int(3.8) accepts a float and truncates it to 3, which violates the stated requirement.
- **C — Incorrect.** round() accepts floating-point values and applies rounding semantics rather than requiring the index protocol.
- **D — Incorrect.** floor() accepts real numbers and rounds down; it does not enforce exact integer-index support.

**Hint:** The required protocol is the one used by slicing and other index operations.

### 4. Python dispatch: singledispatchmethod (Single-select)

A class needs a method whose implementation is selected according to the type of its first argument after self, with additional registered implementations for specific types. Which decorator is designed for this?

A. functools.singledispatchmethod  
B. functools.cached_property  
C. functools.total_ordering  
D. classmethod

**Correct answer: A**

**Option explanations:**
- **A — Correct.** singledispatchmethod extends single-dispatch generic functions to methods; dispatch is based on the type of the first non-self or non-cls argument.
- **B — Incorrect.** cached_property computes and caches an attribute value; it does not select implementations by argument type.
- **C — Incorrect.** total_ordering fills in comparison methods from a smaller set of ordering methods.
- **D — Incorrect.** classmethod changes method binding so the class is passed as the first argument; it does not implement type-based dispatch.

**Hint:** It is the method-oriented counterpart to functools.singledispatch.

### 5. pytest parametrization: pytest_generate_tests (Single-select)

A pytest plugin or conftest.py needs to generate test parameters dynamically during collection, based on a custom command-line option. Which hook is intended for this kind of parametrization?

A. pytest_generate_tests(metafunc)  
B. pytest_runtest_call(item)  
C. pytest_fixture_post_finalizer(fixturedef, request)  
D. pytest_sessionfinish(session, exitstatus)

**Correct answer: A**

**Option explanations:**
- **A — Correct.** pytest_generate_tests receives a Metafunc object during collection and can call metafunc.parametrize() to generate test cases dynamically.
- **B — Incorrect.** This hook runs during the call phase of an individual test, after collection and parametrization.
- **C — Incorrect.** This hook runs after a fixture finalizer; it is not a test-generation hook.
- **D — Incorrect.** This hook runs when the test session is finishing, too late to create collected test cases.

**Hint:** Dynamic parameter generation belongs to collection and receives a Metafunc object.

### 6. pytest reporting: pytest_runtest_logreport (Multi-select)

A plugin wants to observe pytest's reports for the setup, call and teardown phases of test execution. Which statements are correct? Select all that apply.

A. pytest_runtest_logreport receives a TestReport for a test phase.  
B. A report's when attribute can identify setup, call or teardown.  
C. The hook is called only once per test, regardless of which phases ran.  
D. The hook can be used by plugins to collect or display phase outcomes.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** The hook receives a TestReport object describing a test execution phase.
- **B — Correct.** TestReport.when identifies the phase, commonly "setup", "call" or "teardown".
- **C — Incorrect.** Reports are produced for the phases that run, so a test can result in multiple phase reports.
- **D — Correct.** Reporting hooks let plugins observe outcomes and integrate them into summaries or other reporting systems.

**Hint:** Think in terms of separate reports for the lifecycle phases, not one combined result.

### 7. Git metadata: git notes (True / False)

Git notes can attach additional metadata to an existing Git object, such as a commit, without changing that object's commit hash.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Notes are stored separately from the object they annotate, so adding or editing a note does not rewrite the commit object or change its hash.
- **B — Incorrect.** The statement describes the purpose of Git notes: supplemental metadata without modifying the annotated object.

**Hint:** Ask whether the annotation is stored inside the commit object or separately from it.

### 8. Algorithms: sliding-window maximum (True / False)

For an array of n values, a monotonic deque can compute the maximum of every fixed-size sliding window in O(n) total time, because each index is inserted and removed at most once.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** The deque maintains candidate indices in decreasing value order. Each index enters once and leaves at most once, giving O(n) total deque operations.
- **B — Incorrect.** The algorithm does not rescan every window; the amortized one-insertion/one-removal property yields linear total work.

**Hint:** Count how many times each array index can enter and leave the deque.

### 9. Python randomness: independent generators (Multi-select)

A simulation needs two reproducible random streams that do not interfere with each other's state. Which statements about random.Random instances are correct? Select all that apply.

A. Two separately constructed random.Random(seed) instances maintain independent generator states.  
B. Calling random.seed(seed) reseeds the module-level generator used by functions such as random.random().  
C. Calling random.seed(seed) also resets every existing random.Random instance in the process.  
D. A dedicated Random instance can be passed to code that accepts a random-number generator object, avoiding reliance on module-global state.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Each Random instance owns its own pseudorandom state; using separate instances isolates the streams.
- **B — Correct.** The module-level random functions are bound to a hidden shared Random instance, and random.seed() seeds that shared generator.
- **C — Incorrect.** Seeding the module-level generator does not reset independently created Random instances.
- **D — Correct.** Passing an explicit generator makes the source of randomness and its state ownership clear and supports reproducible, isolated streams.
  
**Hint:** Distinguish the module-level shared generator from separately constructed Random objects.

### 10. Python concurrency: threading.local (Single-select)

Several threads execute the same function and each needs an attribute named request_id that is isolated from the other threads. Which standard-library mechanism is designed for per-thread attributes?

A. threading.local()  
B. A single shared dictionary protected by the GIL  
C. functools.cache  
D. multiprocessing.Queue()

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Each thread sees its own attribute namespace on a threading.local instance, so values assigned by one thread are not visible as that attribute in another thread.
- **B — Incorrect.** A shared dictionary remains shared state; the GIL does not provide per-thread value isolation or a general application-level synchronization guarantee.
- **C — Incorrect.** functools.cache memoizes function results; it does not create thread-local attributes.
- **D — Incorrect.** multiprocessing.Queue is an inter-process communication primitive, not a per-thread storage mechanism.

**Hint:** Look for the standard library feature whose name explicitly describes thread-local storage.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | pickle reduction protocol |
| 2 | A | contextlib.aclosing |
| 3 | A | integer-index protocol |
| 4 | A | singledispatchmethod |
| 5 | A | pytest dynamic parametrization |
| 6 | A, B, D | pytest phase reports |
| 7 | True | Git notes |
| 8 | True | monotonic deque |
| 9 | A, B, D | independent random generators |
| 10 | A | threading.local |

## Completion checklist

- [ ] I understand how pickle uses protocol-aware reduction methods.
- [ ] I can close an async generator deterministically after early exit.
- [ ] I can distinguish the integer-index protocol from numeric conversion.
- [ ] I know how to dispatch class methods by argument type.
- [ ] I can generate pytest parameters dynamically during collection.
- [ ] I can interpret pytest reports by setup, call and teardown phase.
- [ ] I understand how Git notes annotate objects without rewriting them.
- [ ] I can explain why a monotonic deque gives O(n) sliding-window maximum.
- [ ] I can isolate reproducible random streams with separate Random instances.
- [ ] I know when to use thread-local storage.
