# Python Week 001 — Quiz 17 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python semantics: dictionary views (Single-select)

What does this code print?

```python
data = {"a": 1, "b": 2}
keys = data.keys()
data["c"] = 3
print("c" in keys)
```

A. False, because keys() returns a snapshot.  
B. True, because dict_keys is a dynamic view of the dictionary.  
C. It raises RuntimeError as soon as the dictionary changes.  
D. True only if keys is converted to a list first.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** A dictionary view is not a copied snapshot; it reflects changes to the underlying dictionary.
- **B — Correct.** dict.keys() returns a dynamic view, so membership reflects the current dictionary keys.
- **C — Incorrect.** Creating or querying the view after the mutation is valid. RuntimeError can arise in some cases when iterating while the dictionary size changes, not simply from this membership test.
- **D — Incorrect.** Converting to a list would create a snapshot, but it is not required for this membership test.

**Hint:** Distinguish a dictionary view from a list created from the dictionary.

### 2. OOP: property setter inheritance (Single-select)

A base class defines a property with a getter and setter. A subclass overrides only the getter by applying `@property` to a method with the same name. What is the usual result when assigning to that property on a subclass instance?

A. The base class setter is automatically combined with the subclass getter.  
B. The subclass property replaces the inherited descriptor, so assignment may fail because the new property has no setter.  
C. Python searches every base class for a setter and calls the first one.  
D. The assignment always creates a new instance attribute and bypasses the property.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Decorating the subclass getter with @property creates a new property object; it does not automatically merge the base property's setter.
- **B — Correct.** The subclass attribute shadows the base descriptor. Unless the subclass property defines a setter, assignment raises AttributeError.
- **C — Incorrect.** Descriptor lookup follows the attribute resolution rules; Python does not automatically combine accessor methods from separate property objects.
- **D — Incorrect.** A property is a data descriptor, so its assignment behavior is not bypassed by simply creating an instance attribute.

**Hint:** Think about whether the subclass created a new property object or modified the base class's existing one.

### 3. Python semantics: dictionary union (Single-select)

What is the value of `merged`?

```python
left = {"x": 1, "y": 2}
right = {"y": 99, "z": 3}
merged = left | right
```

A. {"x": 1, "y": 2, "z": 3}  
B. {"x": 1, "y": 99, "z": 3}  
C. {"y": 2}  
D. The expression raises TypeError.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** For duplicate keys, the right-hand dictionary's value wins.
- **B — Correct.** The union operator creates a new dictionary containing keys from both operands; the value from right replaces left's value for "y".
- **C — Incorrect.** The operation does not keep only intersecting keys.
- **D — Incorrect.** The | operator is supported for dictionaries in modern Python versions.

**Hint:** Resolve the duplicate key by checking which operand appears on the right.

### 4. Vector class: rich comparison (Single-select)

A Vector class should support sorting by its Euclidean magnitude when using `sorted(vectors)`. Which special method should define the less-than comparison?

A. `__lt__`  
B. `__le__`  
C. `__contains__`  
D. `__hash__`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** __lt__ implements the < operator, which sorting uses to compare elements.
- **B — Incorrect.** __le__ implements <=, not the less-than operation used for ordering.
- **C — Incorrect.** __contains__ implements membership testing with in.
- **D — Incorrect.** __hash__ supports hashing and does not define ordering.

**Hint:** Match the operator used by sorting with its corresponding special method.

### 5. pytest: changing the current working directory (Single-select)

A test needs to run code that reads a relative file path, and the test should run from a temporary directory. Which approach is appropriate?

A. Use `monkeypatch.chdir(tmp_path)`.  
B. Use `monkeypatch.syspath_prepend(tmp_path)` only; it changes the working directory.  
C. Use `pytest.raises(tmp_path)`.  
D. Change directories globally at module import time and never restore them.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** monkeypatch.chdir changes the current working directory and restores it after the test's monkeypatch fixture is finalized.
- **B — Incorrect.** syspath_prepend modifies sys.path; it does not change the process working directory.
- **C — Incorrect.** pytest.raises is for asserting exceptions, not filesystem location.
- **D — Incorrect.** Global import-time changes can leak state between tests and make the suite order-dependent.

**Hint:** Choose the monkeypatch helper whose name directly describes changing directories.

### 6. pytest: temporary paths (Multi-select)

Which statements about pytest's `tmp_path` fixture are correct? Select all that apply.

A. It provides a pathlib.Path object for a temporary directory associated with a test invocation.  
B. It is intended for tests that need to create files or directories without polluting the project tree.  
C. Every test using tmp_path receives the exact same directory path for the entire test session.  
D. It can be combined with ordinary pathlib operations such as write_text() and mkdir().

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** tmp_path supplies a Path object for a temporary directory with a lifetime managed by pytest.
- **B — Correct.** It isolates filesystem tests from the repository and from unrelated test data.
- **C — Incorrect.** tmp_path is function-scoped by default, so separate test invocations get separate temporary directories.
- **D — Correct.** Since the object is a pathlib.Path, standard Path methods can be used directly.

**Hint:** Remember both the return type and the default fixture scope.

### 7. Git workflow: reflog recovery (True / False)

The Git reflog can help locate previous values of HEAD or branch references after operations such as reset, and a user may create a new branch at a recovered commit.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Reflog records recent updates to local references, which can help identify a commit that is no longer reachable from the current branch tip.
- **B — Incorrect.** Reflog is specifically useful for recovering or inspecting recent local reference movements.

**Hint:** Think of reflog as a local history of where references such as HEAD have pointed.

### 8. Big O: binary search on a linked list (Single-select)

Why is binary search generally not O(log n) when performed directly on a standard singly linked list?

A. Linked lists cannot store sorted values.  
B. Accessing the middle element requires traversal, so locating successive midpoints does not have the O(1) random access assumed by array-based binary search.  
C. Comparing two linked-list values always costs O(n).  
D. Binary search requires a hash table.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** A linked list can store values in sorted order.
- **B — Correct.** Arrays provide O(1) indexed access; a linked list must traverse nodes to reach a midpoint, making the usual binary-search performance unavailable.
- **C — Incorrect.** Comparing values is typically O(1) for ordinary scalar values; traversal to reach a node is the issue.
- **D — Incorrect.** Binary search does not require hashing.

**Hint:** Identify the data-structure operation that makes midpoint access efficient in an array.

### 9. Two Sum: preserving an API contract (Multi-select)

A Two Sum function is documented to return a pair of original indices, not the values themselves. Which tests help enforce this contract? Select all that apply.

A. Check that the result contains exactly two indices.  
B. Check that both indices are valid positions in the original input and are distinct.  
C. Check that the values at those indices sum to the target.  
D. Check only that the returned pair contains the target value twice.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** It verifies the shape of the return value.
- **B — Correct.** It verifies that the function returns valid, distinct positions rather than values or an invalid repeated index.
- **C — Correct.** It checks the mathematical condition using the original input.
- **D — Incorrect.** The contract is about indices; checking returned values alone does not establish that the indices are correct.

**Hint:** Test the return type/shape, index validity, distinctness, and sum condition separately.

### 10. Debugging: logging levels (True / False)

A DEBUG log message is normally more verbose and lower in severity than an INFO message, so a logger configured at INFO level will usually filter out DEBUG messages.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Standard logging levels are ordered by severity; DEBUG is below INFO, so an INFO threshold excludes DEBUG records.
- **B — Incorrect.** DEBUG is not more severe than INFO; it is intended for detailed diagnostic information.

**Hint:** Recall the standard order: DEBUG, INFO, WARNING, ERROR, CRITICAL.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Dynamic dictionary views |
| 2 | B | Property descriptor inheritance |
| 3 | B | Dictionary union operator |
| 4 | A | Vector rich comparison |
| 5 | A | monkeypatch.chdir |
| 6 | A, B, D | pytest tmp_path |
| 7 | True | Git reflog |
| 8 | B | Linked-list access complexity |
| 9 | A, B, C | Two Sum API contract |
| 10 | True | Logging levels |

## Completion checklist

- [ ] I understand the difference between dictionary views and snapshots.
- [ ] I know how a subclass property can shadow an inherited setter.
- [ ] I can predict the result of dictionary union when keys overlap.
- [ ] I can implement Vector ordering with __lt__.
- [ ] I can isolate relative-path tests with monkeypatch.chdir.
- [ ] I can use tmp_path for safe filesystem tests.
- [ ] I can use reflog to find prior local reference positions.
- [ ] I understand why linked-list midpoint access changes binary-search complexity.
- [ ] I can test a Two Sum function's original-index contract.
- [ ] I understand how logging severity thresholds filter messages.
