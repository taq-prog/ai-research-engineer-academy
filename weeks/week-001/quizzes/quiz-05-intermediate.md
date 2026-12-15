# Python Week 001 — Quiz 5 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** Single-select, multi-select, true/false

This quiz introduces new scenarios across Python semantics, OOP, Vector, pytest, Git workflow, Two Sum, Big O, and debugging. Select the best answer(s) for each question. Detailed feedback for every option is included below each answer key.

---

## Question 1 — Python semantics (Single-select)

What does this code print?

```python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

first = add_item(1)
second = add_item(2)
print(first, second)
```

A. `[1] [2]`  
B. `[1, 2] [1, 2]`  
C. `[1, 2] [2]`  
D. `TypeError`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Each call with `None` creates a new list, so the returned lists are independent.
- **B — Incorrect.** This would require a shared mutable default or explicitly passing the same list to both calls.
- **C — Incorrect.** The first list is not modified during the second call.
- **D — Incorrect.** `None` is accepted and explicitly handled by the function.

---

## Question 2 — OOP / Python semantics (Multi-select)

Which statements about `classmethod`, `staticmethod`, and ordinary instance methods are true? Select all that apply.

A. A `classmethod` receives the class through `cls`.  
B. A `staticmethod` automatically receives `self`.  
C. An ordinary instance method receives the instance through `self`.  
D. A `classmethod` can be used as an alternative constructor.  
E. A `staticmethod` cannot access class attributes under any circumstances.

**Correct answers: A, C, D**

**Option explanations:**
- **A — Correct.** The first parameter of a class method is the class, conventionally named `cls`.
- **B — Incorrect.** A static method receives neither `self` nor `cls` automatically.
- **C — Correct.** When called through an instance, Python supplies that instance as the first argument.
- **D — Correct.** Class methods are commonly used for named constructors and alternative object-creation paths.
- **E — Incorrect.** A static method has no automatically supplied class reference, but it can still access a class by name or obtain it another way.

---

## Question 3 — Vector class (Single-select)

A `Vector` supports `__mul__` for multiplication by a scalar:

```python
class Vector:
    def __mul__(self, scalar):
        return Vector([x * scalar for x in self.values])
```

How should you add support for `2 * vector` without duplicating the multiplication logic?

A. Add `__rmul__`, delegating to `self * scalar`.  
B. Change only `__repr__`.  
C. Add `__iter__`; Python will infer multiplication automatically.  
D. Add `__contains__`.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** For `2 * vector`, Python first tries the left operand's multiplication implementation and can then try `vector.__rmul__(2)`. Delegating to `self * scalar` reuses the existing implementation.
- **B — Incorrect.** `__repr__` controls textual representation, not arithmetic operators.
- **C — Incorrect.** Iteration does not provide multiplication support.
- **D — Incorrect.** `__contains__` implements membership testing with `in`.

---

## Question 4 — Vector class / debugging (True/false)

If a `Vector` implements `__eq__` but does not implement `__hash__`, instances of that class generally cannot be used as dictionary keys.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** When a class overrides `__eq__` without providing a compatible `__hash__`, Python normally makes instances unhashable by setting `__hash__` to `None`. This protects the equality/hash contract.
- **B — Incorrect.** Defining `__eq__` does not automatically make objects hashable. Hashability requires a compatible hash implementation.

---

## Question 5 — pytest (Single-select)

A pytest fixture uses `scope="module"`. How often does it normally run within one test module during a standard test run?

A. Before every test.  
B. Once per test module.  
C. Once per test function that uses it.  
D. Only after all tests have finished.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** This is closer to the behavior of a function-scoped fixture.
- **B — Correct.** A module-scoped fixture is created once for each test module and reused by tests in that module.
- **C — Incorrect.** This describes the usual behavior of a function-scoped fixture.
- **D — Incorrect.** Fixture setup happens before it is needed; teardown happens after its scope has finished.

---

## Question 6 — pytest / debugging (Multi-select)

A test sometimes fails when the whole test suite runs but passes when run alone. Which actions can help identify the cause? Select all that apply.

A. Run tests in randomized order, if a suitable plugin is available.  
B. Check for mutations of global state and shared resources.  
C. Check whether tests leave temporary files or environment variables behind.  
D. Add `sleep(5)` to every test.  
E. Check for dependencies between tests based on execution order.

**Correct answers: A, B, C, E**

**Option explanations:**
- **A — Correct.** Randomized ordering can expose hidden dependencies between tests.
- **B — Correct.** Global state, singleton objects, and shared resources can cause order-dependent failures.
- **C — Correct.** Incomplete cleanup of temporary files or environment variables is a common source of flaky tests.
- **D — Incorrect.** Sleeping can hide race conditions and slow the suite without fixing the underlying cause.
- **E — Correct.** Tests should be independent; reliance on execution order is a common source of intermittent failures.

---

## Question 7 — Git workflow (Single-select)

You accidentally created a commit with the wrong message, but you have not pushed it to the remote. How can you change the latest commit message?

A. `git reset --hard HEAD~1`  
B. `git commit --amend -m "Correct message"`  
C. `git revert HEAD`  
D. `git stash`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** `reset --hard` moves the branch back and discards working-tree changes; it is not the right tool just to edit a commit message.
- **B — Correct.** `git commit --amend` replaces the latest commit, allowing you to update its message. This is straightforward when the commit has not been published.
- **C — Incorrect.** `revert` creates a new commit that undoes the changes from an earlier commit.
- **D — Incorrect.** `stash` temporarily saves uncommitted changes; it does not edit a commit message.

---

## Question 8 — Two Sum / Big O (Single-select)

A Two Sum solution uses a hash map. For each element, it checks for the complement and then inserts the current value. What is its expected time complexity?

A. `O(1)`  
B. `O(log n)`  
C. `O(n)`  
D. `O(n²)`

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** A single lookup or insertion is expected `O(1)), but the algorithm performs operations for every element.
- **B — Incorrect.** Hash-map lookup is not normally a binary search.
- **C — Correct.** For `n` elements, the algorithm performs a constant number of expected `O(1)` hash-map operations per element, giving expected `O(n)) time.
- **D — Incorrect.** `O(n²)` is typical of a nested full scan without an efficient lookup structure.

---

## Question 9 — Big O / Python (True/false)

If an algorithm executes two sequential loops, each iterating over `n` elements, its total time complexity is `O(n²)`.

A. True  
B. False

**Correct answer: B — False**

**Option explanations:**
- **A — Incorrect.** Sequential loops add their costs: `O(n) + O(n) = O(2n) = O(n)`. They are not nested.
- **B — Correct.** Quadratic complexity can arise when one loop is nested inside another and both execute `n` times.

---

## Question 10 — Debugging / Python semantics (Multi-select)

A function must return a copy of a nested structure so that modifying nested lists in the result does not affect the original structure.

```python
data = [[1, 2], [3, 4]]
```

Which approaches can provide this behavior? Select all that apply.

A. `copy.copy(data)`  
B. `copy.deepcopy(data)`  
C. `[row[:] for row in data]`  
D. `new_data = data`

**Correct answers: B, C**

**Option explanations:**
- **A — Incorrect.** A shallow copy creates a new outer list, but the nested lists remain shared objects.
- **B — Correct.** `deepcopy` recursively copies nested objects, when their types support copying.
- **C — Correct.** For this particular structure, it creates a new outer list and a separate shallow copy of each nested list. Since the nested elements are integers, this is sufficient.
- **D — Incorrect.** This only creates another name for the exact same list object.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | Python semantics |
| 2 | A, C, D | OOP |
| 3 | A | Vector |
| 4 | True | Vector / hashing |
| 5 | B | pytest |
| 6 | A, B, C, E | pytest / debugging |
| 7 | B | Git |
| 8 | C | Two Sum / Big O |
| 9 | False | Big O |
| 10 | B, C | Debugging / copying |

## Completion checklist

- [ ] I can explain why mutable defaults should be avoided.
- [ ] I understand the differences between instance methods, class methods, and static methods.
- [ ] I can implement reflected operators for a custom Vector.
- [ ] I understand the relationship between `__eq__` and `__hash__`.
- [ ] I can choose an appropriate pytest fixture scope.
- [ ] I can investigate order-dependent and flaky tests.
- [ ] I know when `git commit --amend` is appropriate.
- [ ] I can explain expected hash-map complexity.
- [ ] I can distinguish sequential loops from nested loops.
- [ ] I understand shallow versus deep copying.
