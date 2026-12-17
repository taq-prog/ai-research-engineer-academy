# Python Week 001 — Quiz 19 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python semantics: exception target lifetime (Single-select)

What happens when this code reaches the final line?

```python
try:
    raise ValueError("invalid")
except ValueError as error:
    print(type(error).__name__)

print(error)
```

A. It prints ValueError twice.  
B. It prints ValueError, then raises NameError.  
C. It prints ValueError, then raises UnboundLocalError.  
D. The exception target remains available until the function returns.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Python clears the exception target after the except block to help break reference cycles involving tracebacks.
- **B — Correct.** The first print displays the exception type. After the except block, the name bound by `except ... as error` is deleted, so the later lookup raises NameError at module scope.
- **C — Incorrect.** UnboundLocalError is a subclass of NameError associated with an unbound local variable; this example is at module scope.
- **D — Incorrect.** The exception target is cleared when the except block exits, not retained until the enclosing function returns.

**Hint:** Remember the special cleanup rule for the name introduced by `except ... as name`.

### 2. OOP: __getattr__ versus __getattribute__ (Single-select)

When is `__getattr__(self, name)` called during normal attribute access?

A. Before every attribute lookup.  
B. Only after ordinary lookup fails to find the requested attribute.  
C. Only when assigning an attribute.  
D. Only for class attributes, never instance attributes.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __getattribute__ is the method invoked for every ordinary attribute lookup; __getattr__ is the fallback.
- **B — Correct.** Python calls __getattr__ when the usual lookup process fails to find the attribute.
- **C — Incorrect.** Assignment is handled through mechanisms such as __setattr__, not __getattr__.
- **D — Incorrect.** __getattr__ can provide fallback behavior for missing instance attribute access.

**Hint:** Contrast the always-invoked lookup hook with the missing-attribute fallback hook.

### 3. Python typing: structural subtyping with Protocol (Single-select)

A class has the required methods and attributes of a typing.Protocol but does not explicitly inherit from that Protocol. Under structural typing, how can a static type checker treat the class?

A. It can consider the class compatible if its structure satisfies the Protocol.  
B. It must reject the class because explicit inheritance is mandatory.  
C. It can accept the class only if the Protocol is decorated with dataclass.  
D. Protocol works only at runtime and has no role in static type checking.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Protocol supports structural subtyping: compatibility is based on the members a type provides, rather than explicit nominal inheritance.
- **B — Incorrect.** Explicit inheritance is not required for structural compatibility with a Protocol.
- **C — Incorrect.** Dataclasses are unrelated to the core Protocol compatibility rule.
- **D — Incorrect.** Protocol is primarily useful for static structural typing; runtime-checkable Protocols provide a limited runtime check when explicitly enabled.

**Hint:** Structural typing asks what operations an object supports, not which base class it names.

### 4. Vector class: rounding protocol (Single-select)

A Vector should support `round(vector, 2)` and return another Vector with each component rounded to two decimal places. Which special method should be implemented?

A. `__format__`  
B. `__round__`  
C. `__floor__`  
D. `__repr__`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __format__ handles formatted string representations, such as format specifications.
- **B — Correct.** The built-in round() delegates to __round__, passing the optional number of digits.
- **C — Incorrect.** __floor__ supports math.floor(), not the general round() protocol.
- **D — Incorrect.** __repr__ controls the developer-facing representation of an object.

**Hint:** Match the built-in function name to its corresponding special method.

### 5. pytest: optional dependencies (Single-select)

A test module contains tests for an integration that requires an optional package. If that package is not installed, the relevant test should be skipped rather than failing during import. Which pytest helper is intended for this situation?

A. `pytest.importorskip("package_name")`  
B. `pytest.raises(ImportError)` around the entire test suite  
C. `pytest.approx("package_name")`  
D. `pytest.fail("package missing")`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** importorskip attempts the import and skips the test or module when the requested module cannot be imported.
- **B — Incorrect.** raises asserts that an exception occurs; it does not express the intended skip behavior.
- **C — Incorrect.** approx is for approximate numeric comparisons.
- **D — Incorrect.** fail marks the test as failed, which is the opposite of a conditional skip.

**Hint:** Look for the pytest helper whose name combines importing with skipping.

### 6. pytest: applying fixtures without requesting them as arguments (Multi-select)

Which statements about `pytest.mark.usefixtures` are correct? Select all that apply.

A. It can request that named fixtures be used for a test function or a test class/module scope where the mark applies.  
B. It injects the fixture's return value into the test function's local variables automatically.  
C. It is useful when a fixture's setup/teardown side effects are needed but the test does not need its returned value.  
D. It replaces fixture definitions, so the named fixture does not need to exist.

**Correct answers: A, C**

**Option explanations:**
- **A — Correct.** usefixtures marks tests to use the named fixtures even when they are not listed as test-function parameters.
- **B — Incorrect.** The fixture value is not passed into a local parameter; request the fixture by name as a function argument when the test needs its value.
- **C — Correct.** It is appropriate for setup/teardown behavior such as configuring an environment or preparing shared test state.
- **D — Incorrect.** The fixture must still be defined and discoverable by pytest.

**Hint:** Distinguish requesting fixture execution from receiving its return value as an argument.

### 7. Git workflow: safer force push (True / False)

When a remote branch may have advanced because another contributor pushed changes, `git push --force-with-lease` is generally safer than `git push --force` because it checks that the remote reference is still at the value the local repository expects.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** --force-with-lease normally refuses to update the remote branch if it has moved unexpectedly since the relevant remote-tracking reference was observed.
- **B — Incorrect.** A plain --force does not provide this lease check and can overwrite remote work without the same protection.

**Hint:** The word "lease" signals a condition that must still hold on the remote before updating it.

### 8. Big O: binary search followed by list insertion (Single-select)

A program uses `bisect_left(items, value)` to find an insertion position in a sorted Python list, then calls `items.insert(position, value)`. What is the overall time complexity for one insertion into a list of n elements?

A. O(log n), because bisect determines the position.  
B. O(1), because the insertion position is already known.  
C. O(n), because shifting elements to make room dominates the logarithmic search.  
D. O(n log n), because every insertion sorts the list again.

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** The search is O(log n), but that is not the full operation.
- **B — Incorrect.** Knowing the position does not eliminate the need to shift later elements in the dynamic array.
- **C — Correct.** bisect_left performs logarithmic search, while list.insert may shift O(n) elements, so the combined operation is O(n).
- **D — Incorrect.** insert does not sort the entire list; it shifts a suffix to open a position.

**Hint:** Analyze both stages separately, then keep the dominant cost.

### 9. Two Sum: accepting a one-pass iterable (Multi-select)

A Two Sum implementation is required to accept any iterable of integers, including a generator, and process its elements in a single pass without materializing and revisiting the entire input. Which design choices support this contract? Select all that apply.

A. Use a single `for` loop over the iterable.  
B. Avoid requiring `len(nums)` or indexing such as `nums[i]`.  
C. Convert the iterable to a list first, then iterate the list twice.  
D. Maintain a dictionary of previously seen values and their positions while consuming the iterable.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** A single traversal works with both reusable collections and one-shot iterators.
- **B — Correct.** General iterables do not necessarily support length queries or random indexing.
- **C — Incorrect.** Materializing and then traversing the data violates the stated one-pass/no-extra-traversal contract and consumes additional memory.
- **D — Correct.** A running dictionary supports complement lookup without needing to revisit earlier input elements.

**Hint:** Design around the iterator protocol rather than list-specific operations.

### 10. Debugging: breakpoint() and the debugger hook (True / False)

Python's built-in `breakpoint()` delegates to the configured debugger hook, so its behavior can be customized through the `PYTHONBREAKPOINT` environment variable.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** breakpoint() calls sys.breakpointhook(); PYTHONBREAKPOINT can configure the hook behavior, including disabling the default debugger entry.
- **B — Incorrect.** breakpoint() is intentionally configurable rather than hard-wired to one debugger implementation.

**Hint:** Recall that breakpoint() is a convenient entry point built on a configurable system hook.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Exception target cleanup |
| 2 | B | __getattr__ fallback |
| 3 | A | Structural typing with Protocol |
| 4 | B | Vector __round__ |
| 5 | A | pytest.importorskip |
| 6 | A, C | pytest.mark.usefixtures |
| 7 | True | Git force-with-lease |
| 8 | C | bisect plus list insertion complexity |
| 9 | A, B, D | Iterable-compatible Two Sum |
| 10 | True | breakpoint() configuration |

## Completion checklist

- [ ] I know when Python clears an exception target after an except block.
- [ ] I can distinguish __getattr__ from __getattribute__.
- [ ] I understand structural compatibility with typing.Protocol.
- [ ] I can implement rounding behavior for a Vector with __round__.
- [ ] I can skip tests when optional dependencies are unavailable.
- [ ] I know when pytest.mark.usefixtures is appropriate.
- [ ] I understand the safety difference between --force and --force-with-lease.
- [ ] I can account for the cost of inserting into a Python list after binary search.
- [ ] I can design Two Sum for a one-pass iterable or generator.
- [ ] I know how breakpoint() can be configured.
