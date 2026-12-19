# Python Week 001 — Quiz 35 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python runtime, typing, import system, pytest, Git, algorithms, concurrency and standard-library data structures.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python runtime: __slots__ inheritance (Single-select)

A base class declares __slots__ = ("x",). A subclass declares __slots__ = ("y",). Assuming neither class otherwise provides an instance dictionary, which statement is correct?

A. Subclass instances have slots for both x and y.  
B. The subclass automatically loses the base class's x slot.  
C. The subclass cannot declare additional slots.  
D. The subclass's y slot is shared by all instances.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Slots are inherited. The subclass adds its own y slot while retaining access to the base class's x slot.
- **B — Incorrect.** A subclass does not discard slots declared by its base class.
- **C — Incorrect.** A subclass can declare additional slots of its own.
- **D — Incorrect.** Instance slots store values per instance; they are not shared class variables.

**Hint:** Consider the combined layout across the inheritance chain.

### 2. Python typing: TypeVar default values (Single-select)

In modern Python typing, a generic class declares a type parameter with a default type, conceptually allowing callers to omit that parameter. What is the purpose of a type-parameter default?

A. It supplies a type argument when one is not explicitly provided and inference does not determine one.  
B. It forces every runtime value to be converted to the default type.  
C. It makes the generic class abstract.  
D. It changes the default value of every instance attribute.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** A default type argument provides a fallback for omitted type parameters, primarily affecting static typing and generic parameter resolution.
- **B — Incorrect.** Type parameters do not automatically coerce runtime values.
- **C — Incorrect.** Generic defaults do not make a class abstract.
- **D — Incorrect.** A type-parameter default is unrelated to runtime instance attribute defaults.

**Hint:** Distinguish a default type argument from a default value stored on an object.

### 3. Import system: importlib.util.find_spec (Single-select)

A tool wants to check whether a module can be located by Python's import machinery without importing and executing the module itself. Which API is designed for this lookup?

A. importlib.util.find_spec("package.module")  
B. importlib.import_module("package.module")  
C. runpy.run_module("package.module")  
D. inspect.getmembers("package.module")

**Correct answer: A**

**Option explanations:**
- **A — Correct.** find_spec() asks the import system to find a module specification and generally does not execute the target module's code.
- **B — Incorrect.** import_module() imports the module, which normally executes its top-level code on first import.
- **C — Incorrect.** run_module() executes the module as a script-like module.
- **D — Incorrect.** getmembers() inspects an object; passing a module-name string does not perform import discovery.

**Hint:** Look for the function whose name refers to locating an import specification.

### 4. Vector class: __contains__ membership protocol (Single-select)

A Vector class wants to support the expression value in vector with a custom membership rule. Which special method implements this protocol?

A. __contains__  
B. __has__  
C. __member__  
D. __iter_contains__

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The membership test operator uses __contains__ when available. If it is absent, Python can fall back to iteration or the sequence protocol.
- **B — Incorrect.** __has__ is not a Python data-model method for membership tests.
- **C — Incorrect.** __member__ is not a standard special method.
- **D — Incorrect.** __iter_contains__ is not part of the membership protocol.

**Hint:** The special method name corresponds directly to the English phrase “contains”.

### 5. pytest: customizing test IDs with pytest_make_parametrize_id (Single-select)

A pytest plugin wants to customize the automatically generated ID for individual parameter values used by parametrization. Which hook can provide a custom ID for a value?

A. pytest_make_parametrize_id(config, val, argname)  
B. pytest_runtest_call(item)  
C. pytest_sessionfinish(session, exitstatus)  
D. pytest_report_header(config)

**Correct answer: A**

**Option explanations:**
- **A — Correct.** pytest_make_parametrize_id can return a string ID for a parameter value, allowing plugins to customize parametrized test IDs.
- **B — Incorrect.** pytest_runtest_call runs the test call phase; it does not generate parametrization IDs.
- **C — Incorrect.** pytest_sessionfinish runs at the end of a test session.
- **D — Incorrect.** pytest_report_header contributes text to the report header, not parameter IDs.

**Hint:** The hook name includes the action it performs: making a parametrization ID.

### 6. pytest: fixture scope and dependency constraints (Multi-select)

A session-scoped fixture depends on another fixture. Which statements are correct? Select all that apply.

A. A session-scoped fixture can depend on another session-scoped fixture.  
B. A session-scoped fixture cannot depend on a function-scoped fixture because that would require a broader-lived fixture to depend on a narrower-lived one.  
C. A function-scoped fixture can depend on a session-scoped fixture.  
D. Pytest automatically promotes every dependency to the widest scope in the dependency graph.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** Fixtures with compatible session scope can depend on one another.
- **B — Correct.** Pytest raises a ScopeMismatch when a broader-scoped fixture attempts to use a narrower-scoped fixture.
- **C — Correct.** A function-scoped fixture can use a session-scoped fixture because the session fixture outlives each function-scoped instance.
- **D — Incorrect.** Pytest does not silently promote fixture scopes; incompatible dependencies are reported rather than automatically rewritten.

**Hint:** A dependency must remain available for at least as long as the fixture that uses it.

### 7. Git: intent-to-add (True / False)

The command git add -N <path> records an intent-to-add entry in the index. This allows the new file to appear in relevant diffs as an addition without staging its full contents in the ordinary way.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** The -N (or --intent-to-add) option records that the path is intended to be added, making it visible in diffs while leaving the content unstaged for a later normal add.
- **B — Incorrect.** The statement describes the intent-to-add behavior. It is distinct from fully staging the file's contents.

**Hint:** The option is short for “intent to add,” not “stage everything now.”

### 8. Algorithms: monotonic stack for next greater element (True / False)

For an array, a monotonic decreasing stack can be used to find the next greater element for each position in O(n) total time, because each element is pushed and popped at most once.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Each array element enters the stack once and leaves it at most once. Although an individual iteration may pop several elements, the total number of pushes and pops is linear.
- **B — Incorrect.** The nested-looking while loop does not imply O(n²) total work because each element can be popped only once.

**Hint:** Use an aggregate count of stack operations rather than multiplying the apparent nested loops.

### 9. Concurrency: threading.Barrier (Multi-select)

Several worker threads must wait until all members of a fixed group have reached the same phase before any of them proceeds. Which statements about threading.Barrier are correct? Select all that apply.

A. A barrier releases waiting parties once the configured number of threads have called wait().  
B. A barrier can be reused for subsequent phases after it has been released, unless it has been broken or reset.  
C. A timeout or a broken barrier can cause waiting calls to raise BrokenBarrierError.  
D. A barrier automatically protects shared application data from race conditions after release.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** Barrier coordinates a fixed number of parties and releases them when the required number has arrived.
- **B — Correct.** A barrier is cyclic and can be used for multiple generations, subject to its state and reset/broken behavior.
- **C — Correct.** Timeouts and other broken-barrier conditions can break the barrier and cause BrokenBarrierError for participants.
- **D — Incorrect.** A barrier coordinates phase arrival; it is not a general lock and does not make shared data access race-free.

**Hint:** A barrier is a rendezvous point, not a mutual-exclusion primitive.

### 10. Standard library: collections.defaultdict factory behavior (Single-select)

A defaultdict is created as defaultdict(list). What happens when code accesses a missing key using mapping subscription, such as items["new"]?

A. The default factory is called, its result is stored under the key, and that result is returned.  
B. The factory is called only by items.get("new"), but not by subscription.  
C. A KeyError is always raised because the key is missing.  
D. The factory is called once at defaultdict construction and the same list is shared by every missing key.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** __missing__ invokes the default factory for subscription lookup, stores the new value under the missing key, and returns it.
- **B — Incorrect.** get() does not invoke the default factory for a missing key; subscription is the operation that triggers __missing__.
- **C — Incorrect.** A configured default factory prevents KeyError for subscription lookup of a missing key, provided the factory returns normally.
- **D — Incorrect.** The factory is called separately for each missing key, creating a distinct list in this example.

**Hint:** Compare bracket subscription with the mapping get() method.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | inherited __slots__ |
| 2 | A | generic type-parameter defaults |
| 3 | A | importlib.util.find_spec |
| 4 | A | Vector __contains__ |
| 5 | A | pytest_make_parametrize_id |
| 6 | A, B, C | pytest fixture scope dependencies |
| 7 | True | Git intent-to-add |
| 8 | True | monotonic stack complexity |
| 9 | A, B, C | threading.Barrier |
| 10 | A | defaultdict factory |

## Completion checklist

- [ ] I can explain how slots are inherited by subclasses.
- [ ] I understand the difference between type-parameter defaults and runtime values.
- [ ] I can locate a module specification without importing the target module.
- [ ] I know how Python implements the membership test protocol.
- [ ] I can identify the pytest hook for custom parametrization IDs.
- [ ] I understand valid fixture scope dependency directions.
- [ ] I can explain Git's intent-to-add index state.
- [ ] I can derive linear complexity for a monotonic-stack algorithm.
- [ ] I can coordinate worker phases with threading.Barrier.
- [ ] I understand when defaultdict invokes its factory.
