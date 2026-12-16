# Python Week 001 — Quiz 5: Fresh Intermediate Set

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector protocols, pytest, Git workflow, Two Sum, Big O and debugging.

This is an additional Quiz 5 set. The existing `quiz-05-intermediate.md` is preserved. Select one answer for single-select questions and every valid answer for multi-select questions.

---

## Questions

### 1. Python truth-value semantics (Single-select)

Consider this class:

```python
class Batch:
    def __len__(self):
        return 0

    def __bool__(self):
        return True

batch = Batch()
print(bool(batch))
```

What is printed?

A. `False`, because `__len__` returns zero.  
B. `True`, because `__bool__` takes precedence over `__len__`.  
C. `0`, because Python returns the result of `__len__` directly.  
D. A `TypeError`, because both methods cannot be defined together.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Python consults `__bool__` first when it is defined; `__len__` is only the fallback for truth testing.
- **B — Correct.** The explicit `__bool__` method returns `True`, so the object is truthy even though its length is zero.
- **C — Incorrect.** `bool()` returns a Boolean value, not the integer returned by `__len__`.
- **D — Incorrect.** Defining both methods is valid; Python has a defined precedence between them.

**Hint:** Recall the order Python uses when an object defines both truth-value hooks.

### 2. OOP and method resolution order (Single-select)

What does this code print?

```python
class A:
    def label(self):
        return "A"

class B(A):
    def label(self):
        return "B" + super().label()

class C(A):
    def label(self):
        return "C" + super().label()

class D(B, C):
    pass

print(D().label())
```

A. `BA`  
B. `BCA`  
C. `BCAA`  
D. `CA`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** This would be the result if the lookup moved from `B` directly to `A`, skipping `C`.
- **B — Correct.** The MRO is `D → B → C → A`. The cooperative `super()` call in `B` continues to `C`, whose `super()` continues to `A`, producing `BCA`.
- **C — Incorrect.** The method in `A` is called once at the end of the MRO, not twice.
- **D — Incorrect.** Lookup starts with `B`, the first listed base class in `D(B, C)`, so the result cannot start with `C`.

**Hint:** Write down the class's method resolution order before tracing each `super()` call.

### 3. Vector iteration protocol (Single-select)

A `Vector` stores numeric components in `self.values`. You want this expression to work and return the sum of the components:

```python
total = sum(vector)
```

Which implementation directly provides the iteration protocol needed by `sum`?

A. Define `__iter__` to return `iter(self.values)`.  
B. Define `__len__` to return the vector's magnitude.  
C. Define `__repr__` to return a string containing the components.  
D. Define `__add__` to concatenate two vectors.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** `sum` consumes an iterable; returning an iterator over the stored components makes the Vector iterable.
- **B — Incorrect.** A length method does not expose the sequence of values for iteration, and magnitude is not the number of components.
- **C — Incorrect.** A textual representation is for display and does not make the object iterable.
- **D — Incorrect.** Addition defines an arithmetic operation between operands, not the iteration protocol.

**Hint:** Consider which special method supplies values one by one to a `for` loop.

### 4. pytest exception assertions (Single-select)

A function is expected to raise `ValueError` when given an invalid configuration. Which test verifies both that the exception is raised and that its message contains the word `missing`?

A.
```python
with pytest.raises(ValueError, match="missing"):
    load_config({})
```

B.
```python
try:
    load_config({})
except ValueError:
    pass
assert True
```

C.
```python
assert load_config({}) is ValueError
```

D.
```python
pytest.raises(load_config({}), ValueError)
```

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The context manager fails the test if the expected exception is not raised, and `match` checks the exception message using a regular expression.
- **B — Incorrect.** This does not verify the message, and the unconditional assertion passes even if no exception is raised.
- **C — Incorrect.** It compares the function's return value with the exception class; it does not assert exception behavior.
- **D — Incorrect.** This is not the `pytest.raises` calling convention; the expected exception class belongs in the context manager argument.

**Hint:** Use pytest's context-manager form when the code under test is expected to raise.

### 5. Git workflow: cherry-picking (Single-select)

A teammate has committed a self-contained fix on branch `bugfix`. You are on branch `release` and want to apply that one commit without merging all of `bugfix`. Which command is designed for this?

A. `git merge bugfix`  
B. `git cherry-pick <commit>`  
C. `git stash apply bugfix`  
D. `git fetch <commit>`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Merging the branch integrates its branch history, potentially including multiple commits rather than selecting just one.
- **B — Correct.** Cherry-pick applies the changes introduced by the selected commit onto the current branch, creating a new commit.
- **C — Incorrect.** Stash commands manage uncommitted working-tree changes; they do not select a commit from another branch.
- **D — Incorrect.** Fetch retrieves objects and references from a remote; it does not apply a selected commit to the current branch.

**Hint:** Look for the Git operation whose purpose is to replay one chosen commit onto the current branch.

### 6. Two Sum on a sorted array (Multi-select)

The input array is already sorted in non-decreasing order. The task is to return the two indices of distinct elements whose values sum to `target`, or a documented no-solution result. Which statements about the two-pointer approach are correct? Select all that apply.

A. Start one pointer at each end of the array and move a pointer based on whether the current sum is below or above the target.  
B. The approach can run in `O(n)` time with `O(1)` auxiliary space.  
C. If the current sum is too small, moving the right pointer left is the only safe move.  
D. When a matching pair is found, the implementation must use two different indices.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Because the array is sorted, a sum that is too small can be increased by moving the left pointer right; a sum that is too large can be decreased by moving the right pointer left.
- **B — Correct.** Each pointer moves inward at most `n` times, and the algorithm needs only a fixed number of index variables.
- **C — Incorrect.** When the sum is too small, moving the right pointer left makes the selected right value no larger and cannot help increase the sum; move the left pointer right instead.
- **D — Correct.** A valid pair must use two distinct positions, even if the two values are equal.

**Hint:** Use the sorted order to determine which pointer movement can move the sum toward the target.

### 7. pytest fixture finalization (Multi-select)

A fixture creates a temporary external resource and must always release it, including when the test fails. Which approaches can register cleanup that pytest will run during fixture teardown? Select all that apply.

A. Put cleanup code after `yield` in a yield fixture.  
B. Register a cleanup callable with `request.addfinalizer(cleanup)`.  
C. Put cleanup after the test function's final assertion, outside the fixture.  
D. Call the fixture function directly from another test to trigger its teardown.

**Correct answers: A, B**

**Option explanations:**
- **A — Correct.** For a yield fixture, code after `yield` is executed during teardown after the dependent test has finished.
- **B — Correct.** `request.addfinalizer` registers a callable for pytest to run when the fixture is torn down.
- **C — Incorrect.** If an assertion fails before that line, the cleanup is skipped; it is not registered with pytest's fixture lifecycle.
- **D — Incorrect.** Fixtures are managed by pytest and should be requested through dependency injection, not called directly as ordinary functions.

**Hint:** Think about cleanup mechanisms that are attached to the fixture lifecycle rather than the test's normal control flow.

### 8. Big O: recursive auxiliary space (True / False)

A recursive function makes at most one nested call for each remaining element of an input list of length `n`. Even if it creates no additional lists or dictionaries, its call stack can require `O(n)` auxiliary space.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Each active recursive call occupies a stack frame. With recursion depth proportional to `n`, the call stack also grows proportionally to `n`.
- **B — Incorrect.** Auxiliary space includes the call stack, not only explicitly created containers; recursive depth can therefore consume linear space.

**Hint:** Include active function calls when accounting for memory usage.

### 9. Python debugging with breakpoints (Single-select)

You want execution to pause at a specific line so you can inspect local variables interactively while debugging. Which statement is the standard built-in way to request this?

A. `breakpoint()`  
B. `traceback()`  
C. `locals().pause()`  
D. `assert debugger`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** `breakpoint()` invokes Python's configured breakpoint hook, which normally enters the debugger in an interactive environment.
- **B — Incorrect.** The `traceback` module helps format or print exception tracebacks; it is not the standard pause-and-inspect call.
- **C — Incorrect.** `locals()` returns a mapping of local names and values; that mapping has no `pause` method.
- **D — Incorrect.** `assert` checks a condition and may be removed under optimization; it does not start an interactive debugger.

**Hint:** Recall the built-in function intended as a convenient entry point for a debugger.

### 10. Git rebase continuation (True / False)

During an interactive rebase, after resolving a conflict in the current commit and staging the resolved file, the normal command to continue replaying the remaining commits is `git rebase --continue`.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Once the conflict is resolved and the resolution is staged, `git rebase --continue` resumes the paused rebase sequence.
- **B — Incorrect.** `git rebase --abort` would abandon the rebase and return to the original branch state; it does not continue replaying commits.

**Hint:** Distinguish the command that resumes a paused operation from the command that cancels it.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Truth-value protocol |
| 2 | B | OOP / MRO / cooperative super |
| 3 | A | Vector iteration |
| 4 | A | pytest.raises |
| 5 | B | Git cherry-pick |
| 6 | A, B, D | Two Sum / two pointers |
| 7 | A, B | pytest fixture cleanup |
| 8 | True | Big O / recursive space |
| 9 | A | Debugging / breakpoint |
| 10 | True | Git rebase workflow |

## Completion checklist

- [ ] I can explain the precedence of `__bool__` and `__len__`.
- [ ] I can trace cooperative multiple inheritance using the MRO.
- [ ] I can make a Vector iterable for built-in functions such as `sum`.
- [ ] I can test exception type and message with `pytest.raises`.
- [ ] I understand when cherry-pick is preferable to merging a whole branch.
- [ ] I can solve Two Sum on an already sorted array with two pointers.
- [ ] I can register fixture cleanup reliably.
- [ ] I include recursive call-stack usage in auxiliary-space analysis.
- [ ] I can enter an interactive debugger with `breakpoint()`.
- [ ] I know how to resume a rebase after resolving and staging a conflict.
