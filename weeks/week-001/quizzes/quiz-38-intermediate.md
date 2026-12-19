# Python Week 001 — Quiz 38 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python packaging, resource management, pattern matching, runtime diagnostics, pytest, Git, algorithms and async programming.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python resources: importlib.resources.files (Single-select)

A package includes a data file named defaults.json. The package may be installed inside a zip archive, so the code should not assume the resource is a normal filesystem path. Which approach is designed to access package resources?

A. importlib.resources.files("mypackage").joinpath("defaults.json")  
B. os.getcwd() + "/mypackage/defaults.json"  
C. inspect.getfile("mypackage") + "/defaults.json"  
D. sys.path[0] + "/mypackage/defaults.json"

**Correct answer: A**

**Option explanations:**
- **A — Correct.** importlib.resources provides a Traversable interface for package resources and does not require the package to be installed as an ordinary directory.
- **B — Incorrect.** The current working directory is unrelated to the package's installation location and may change.
- **C — Incorrect.** inspect.getfile() is not a portable resource-access API and assumes a filesystem location.
- **D — Incorrect.** sys.path entries describe import search locations, not a reliable package-resource path.

**Hint:** Choose the API specifically designed for resources bundled inside importable packages.

### 2. Python packaging: entry point metadata (Single-select)

An application wants to discover third-party plugins that advertise themselves under the entry-point group "myapp.plugins". Which standard-library API is intended for querying installed distribution entry points?

A. importlib.metadata.entry_points()  
B. pkgutil.walk_packages()  
C. sys.modules.values()  
D. ast.walk()

**Correct answer: A**

**Option explanations:**
- **A — Correct.** importlib.metadata.entry_points() exposes entry points declared by installed distributions, which can be filtered by group.
- **B — Incorrect.** walk_packages() discovers importable packages on paths; it does not read plugin entry-point metadata.
- **C — Incorrect.** sys.modules contains modules already loaded in the current interpreter, not all installed plugin declarations.
- **D — Incorrect.** ast.walk() traverses syntax-tree nodes and has no role in installed distribution metadata.

**Hint:** Entry points are package metadata, not a scan of imported modules.

### 3. Python pattern matching: __match_args__ (Single-select)

A class is matched positionally in a class pattern, such as Point(3, 4). What does the class attribute __match_args__ control?

A. The attribute names used to map positional pattern elements to class attributes.  
B. The order in which instances are sorted.  
C. The names included by vars(instance).  
D. The arguments automatically passed to __init__.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** __match_args__ defines the attribute-name order used by positional class patterns.
- **B — Incorrect.** Sorting uses comparison methods or a key function, not __match_args__.
- **C — Incorrect.** vars() exposes an instance dictionary when available; pattern matching metadata does not define it.
- **D — Incorrect.** __match_args__ does not change object construction or the __init__ signature.

**Hint:** It maps positional pattern arguments to named attributes.

### 4. Python diagnostics: sys.audit (Single-select)

A program wants to observe certain security-relevant runtime events, such as file-opening or process-related operations, through Python's auditing mechanism. Which API registers an audit hook?

A. sys.addaudithook(hook)  
B. sys.settrace(hook)  
C. sys.setprofile(hook)  
D. warnings.filterwarnings(hook)

**Correct answer: A**

**Option explanations:**
- **A — Correct.** sys.addaudithook() registers a callable that receives audit events and their arguments.
- **B — Incorrect.** settrace() installs a tracing function for debugging and execution tracing.
- **C — Incorrect.** setprofile() installs a profiling callback for call/return and related events.
- **D — Incorrect.** filterwarnings() configures warning filtering; it does not observe audit events.

**Hint:** The audit API is explicitly named after the event mechanism.

### 5. pytest: deselecting collected tests (Single-select)

A plugin wants to remove selected test items from the run during collection and report those items as deselected. Which hook is the appropriate place to do this?

A. pytest_collection_modifyitems(session, config, items)  
B. pytest_runtest_call(item)  
C. pytest_fixture_setup(fixturedef, request)  
D. pytest_unconfigure(config)

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The hook can modify the collected items list and should use the pytest_deselected hook to report removed items to other plugins.
- **B — Incorrect.** This hook runs when an individual test's call phase is executed, after collection.
- **C — Incorrect.** This hook participates in fixture setup, not test selection.
- **D — Incorrect.** This hook runs during plugin/configuration cleanup, long after collection.

**Hint:** Test selection is a collection-stage operation, before the runtest phases.

### 6. pytest: temporary monkeypatch contexts (Multi-select)

A test needs to apply a group of monkeypatches temporarily within only part of the test body, then restore them before the test ends. Which statements about monkeypatch.context() are correct? Select all that apply.

A. It creates a context manager whose patches are undone when that context exits.  
B. It can be useful when a patch should not remain active for the rest of the test.  
C. It makes patches permanent for the entire pytest session.  
D. It can be used with a with statement.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Exiting the context restores changes made through that context's monkeypatch object.
- **B — Correct.** The narrower lifetime is useful when code later in the same test must run with the original behavior.
- **C — Incorrect.** The context is specifically intended to scope and undo patches, not make them session-wide.
- **D — Correct.** monkeypatch.context() returns a context manager and is intended for use with with.

**Hint:** Focus on the lifetime boundary established by the context manager.

### 7. Git: path-specific attributes (True / False)

A .gitattributes rule can assign attributes to paths and influence operations such as text handling, diff behavior or merge behavior. These attributes are distinct from .gitignore rules, which determine whether untracked paths are ignored.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Git attributes configure path-specific behavior for Git operations, whereas ignore rules affect which untracked files Git considers for status and addition.
- **B — Incorrect.** The statement accurately distinguishes the purpose of attributes from ignore patterns.

**Hint:** One mechanism configures how Git treats a path; the other helps exclude untracked paths from consideration.

### 8. Algorithms: sweep-line event ordering (True / False)

For interval overlap counting, a sweep-line algorithm can sort interval start/end events and process them in O(n log n) time. When intervals are half-open [start, end), an end event at coordinate x should be processed before a start event at the same coordinate if touching intervals are not considered overlapping.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** In half-open intervals, an interval ending at x is no longer active at x, while one starting at x becomes active there. Processing ends before starts preserves the non-overlap of touching intervals.
- **B — Incorrect.** Processing starts first would temporarily count touching intervals as overlapping at the shared boundary.

**Hint:** At a shared endpoint, ask whether an interval ending there is still active.

### 9. Async Python: asyncio.timeout (Multi-select)

Inside an async function, code uses async with asyncio.timeout(2): around an awaited operation. Which statements are correct? Select all that apply.

A. The context manager cancels the current task when the timeout expires.  
B. The timeout context transforms the cancellation it initiates into TimeoutError outside the context manager.  
C. The timeout mechanism can interrupt arbitrary synchronous CPU-bound code immediately.  
D. The timeout is based on the event loop's asynchronous scheduling and cancellation behavior.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** When the deadline expires, the timeout context cancels the current task to interrupt its asynchronous work.
- **B — Correct.** The context manager handles the cancellation it initiated and exposes it as TimeoutError to code outside the context.
- **C — Incorrect.** It cannot forcibly interrupt arbitrary synchronous code that blocks the event loop.
- **D — Correct.** asyncio timeouts rely on event-loop scheduling and cooperative cancellation at await points.

**Hint:** Async timeouts use task cancellation; they are not hard preemptive execution limits.

### 10. Standard library: tempfile.TemporaryDirectory (Single-select)

A test needs a temporary directory and all files created inside it should be removed automatically when the test leaves a block. Which standard-library API is the most suitable?

A. tempfile.TemporaryDirectory() used as a context manager  
B. tempfile.mktemp()  
C. os.mkdir("temporary-test-directory")  
D. tempfile.gettempdir()

**Correct answer: A**

**Option explanations:**
- **A — Correct.** TemporaryDirectory creates a temporary directory and cleans it up when its context manager exits.
- **B — Incorrect.** mktemp() only returns a name and is unsafe because it does not atomically create the file or directory.
- **C — Incorrect.** mkdir() creates a directory but does not provide automatic cleanup or a unique temporary location.
- **D — Incorrect.** gettempdir() returns the system's temporary-directory path; it does not create or manage a temporary directory for the test.

**Hint:** Choose the API that combines creation, scoped lifetime and automatic cleanup.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | importlib.resources |
| 2 | A | importlib.metadata entry points |
| 3 | A | __match_args__ |
| 4 | A | sys.addaudithook |
| 5 | A | pytest collection deselection |
| 6 | A, B, D | monkeypatch.context |
| 7 | True | .gitattributes |
| 8 | True | sweep-line interval ordering |
| 9 | A, B, D | asyncio.timeout |
| 10 | A | tempfile.TemporaryDirectory |

## Completion checklist

- [ ] I can access package resources without assuming they are ordinary filesystem files.
- [ ] I know how to discover installed plugins through entry-point metadata.
- [ ] I understand how __match_args__ maps positional class patterns.
- [ ] I can distinguish audit hooks from tracing and profiling hooks.
- [ ] I know how pytest plugins deselect collected tests.
- [ ] I can scope monkeypatch changes to a temporary context.
- [ ] I understand the difference between Git attributes and ignore rules.
- [ ] I can reason about event ordering for half-open intervals.
- [ ] I understand how asyncio.timeout uses cancellation.
- [ ] I can create and automatically clean up temporary directories.
