# Python Week 001 — Quiz 10 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

This set adds fresh scenarios and avoids reusing questions from earlier Week 001 quizzes. Select one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python semantics: chained comparisons (Single-select)

What does this code print?

~~~python
def mark(value):
    print(value)
    return value

result = mark(1) < mark(2) < mark(3)
print(result)
~~~

A.
~~~text
1
2
3
True
~~~

B.
~~~text
1
2
True
~~~

C.
~~~text
1
2
3
False
~~~

D. It raises **TypeError** because chained comparisons are not supported.

**Correct answer: A**

**Option explanations:**
- **A — Correct.** A chained comparison evaluates each operand at most once. Both comparisons are true, so all three calls occur and the final result is **True**.
- **B — Incorrect.** The third operand is still needed to evaluate 2 < 3, so mark(3) is called.
- **C — Incorrect.** The values satisfy both comparisons: 1 < 2 and 2 < 3.
- **D — Incorrect.** Chained comparisons are a standard Python feature and behave similarly to mathematical chained inequalities.

**Hint:** Think of a < b < c as a combined comparison, not as two unrelated expressions that evaluate b twice.

### 2. OOP: abstract base classes (Single-select)

You want to prevent a base class from being instantiated until a subclass implements its required area() method. Which standard-library mechanism is designed for this?

A. **dataclasses.dataclass**  
B. **abc.ABC** together with **@abstractmethod**  
C. **typing.final**  
D. **__slots__**

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Dataclasses generate methods such as __init__ and __repr__; they do not make methods abstract.
- **B — Correct.** A class derived from ABC can declare an abstract method with @abstractmethod; Python prevents instantiation until concrete subclasses implement the abstract methods.
- **C — Incorrect.** typing.final is a typing marker indicating that a class should not be subclassed or a method should not be overridden; it does not enforce abstract implementation.
- **D — Incorrect.** __slots__ controls instance attribute storage and does not define an abstract interface.

**Hint:** Look for the module whose name is short for abstract base classes.

### 3. Vector class: dot product (Single-select)

A Vector class stores components in self.values. You want the expression a @ b to calculate the dot product of two vectors. Which special method should implement this operator?

A. **__matmul__**  
B. **__mod__**  
C. **__contains__**  
D. **__round__**

**Correct answer: A**

**Option explanations:**
- **A — Correct.** Python dispatches the @ operator to __matmul__ (and to the reflected counterpart when appropriate). This is a natural operator hook for a dot product.
- **B — Incorrect.** __mod__ implements the modulo operator %.
- **C — Incorrect.** __contains__ implements membership checks such as value in vector.
- **D — Incorrect.** __round__ customizes the built-in round() operation.

**Hint:** Match the operator symbol @ with its corresponding data-model method.

### 4. pytest: expected failures (Single-select)

A known bug is documented, and a test is temporarily marked as expected to fail. You want the test suite to report a failure if the test unexpectedly starts passing, so the marker can be removed. Which declaration expresses that policy?

A. **@pytest.mark.skip**  
B. **@pytest.mark.xfail(strict=True)**  
C. **@pytest.mark.parametrize("strict", [True])**  
D. **@pytest.fixture(autouse=True)**

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** skip prevents the test from running; it does not check whether the known bug has been fixed.
- **B — Correct.** With strict=True, an unexpected pass (XPASS) is treated as a test failure, prompting the team to revisit the marker.
- **C — Incorrect.** Parametrization supplies test inputs; it does not configure expected-failure behavior.
- **D — Incorrect.** autouse controls whether a fixture is requested automatically; it is unrelated to expected failures.

**Hint:** The strict option changes how pytest treats an unexpected pass.

### 5. Git workflow: finding a regression (Single-select)

A test passed several commits ago but fails on the current branch. You suspect one commit in the range introduced the regression and can run the test automatically at each step. Which Git command helps identify the first bad commit?

A. **git bisect**  
B. **git reflog expire**  
C. **git cherry-pick**  
D. **git archive**

**Correct answer: A**

**Option explanations:**
- **A — Correct.** git bisect performs a binary search through commit history using good/bad markers and can run a supplied test command at each candidate commit.
- **B — Incorrect.** This manages reflog entry expiration; it does not search commits for a regression.
- **C — Incorrect.** Cherry-pick applies a selected commit to the current branch rather than locating the commit that introduced a bug.
- **D — Incorrect.** Archive exports a tree of files; it does not perform regression analysis.

**Hint:** Think of a Git command that uses binary search over the commit history.

### 6. Two Sum: one-pass hash map (Multi-select)

Consider this implementation for an unsorted list:

~~~python
def two_sum(nums, target):
    seen = {}
    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index
    return None
~~~

Which statements are correct? Select all that apply.

A. It checks for the complement before storing the current value, so it cannot pair an element with itself during the same iteration.  
B. With expected constant-time dictionary operations, its expected time complexity is O(n).  
C. It always returns the lexicographically smallest valid pair of indices.  
D. It supports negative integers and repeated values.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** The current index is not in seen until after the lookup, which prevents a single element from being used twice.
- **B — Correct.** The loop visits each element once and performs a constant number of expected O(1) dictionary operations per iteration.
- **C — Incorrect.** The function returns the first valid pair encountered by its left-to-right scan; that is not necessarily the lexicographically smallest pair among all valid answers.
- **D — Correct.** Dictionary keys can be negative integers, and repeated values are handled because a later occurrence can match an earlier stored index.

**Hint:** Trace the order of lookup and insertion, then distinguish “first pair found” from “smallest pair by index”.

### 7. Big O: expected versus worst-case lookup (True / False)

Python dictionary lookup is expected to be O(1) on average, but in a pathological collision-heavy case it can degrade to O(n).

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Hash tables provide expected constant-time lookup under typical hash distribution assumptions; severe collisions can require examining many entries.
- **B — Incorrect.** Describing dictionary lookup as unconditionally constant-time ignores collision behavior and the distinction between expected and worst-case complexity.

**Hint:** Big O analysis should distinguish typical hash-table behavior from pathological inputs.

### 8. Debugging: reading tracebacks (Multi-select)

A Python traceback shows several stack frames and ends with KeyError: 'user_id'. Which statements are sound debugging practices? Select all that apply.

A. Start with the final exception type and message to identify what failed.  
B. Read the traceback frames from the bottom upward to locate the line where the exception was raised, then follow callers as needed.  
C. Assume the first line of the traceback is always the exact line that caused the exception.  
D. Inspect the relevant mapping and the code path that accesses the 'user_id' key.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** The final line identifies the exception type and often gives the key detail needed to begin diagnosis.
- **B — Correct.** The innermost frame near the exception is where it was raised; caller frames provide the path that led there.
- **C — Incorrect.** The first displayed frame is commonly the outermost call site, not necessarily the precise line where the exception originated.
- **D — Correct.** A KeyError indicates a missing mapping key, so checking the mapping's contents and the assumptions around that lookup is directly relevant.

**Hint:** Separate the location where the exception was raised from the sequence of calls that led to it.

### 9. Python semantics: identity and interning (True / False)

Python guarantees that two separately created equal strings will always be the same object, so using is to compare string values is reliable.

A. True  
B. False

**Correct answer: B — False**

**Option explanations:**
- **A — Incorrect.** Some strings may be interned or reused as an implementation optimization, but this is not a general identity guarantee for equal strings.
- **B — Correct.** Use == for value equality. The is operator checks whether two references point to the exact same object.

**Hint:** Remember the difference between an implementation optimization and a language-level guarantee.

### 10. Git workflow: worktree isolation (Single-select)

You need to inspect or fix another branch while keeping your current working directory and uncommitted work intact. Which Git feature creates a second working directory attached to the same repository?

A. **git worktree add**  
B. **git stash drop**  
C. **git reset --soft**  
D. **git clean -fd**

**Correct answer: A**

**Option explanations:**
- **A — Correct.** git worktree add creates an additional working tree associated with the same repository, allowing different branches to be checked out in separate directories.
- **B — Incorrect.** stash drop deletes a stash entry; it does not create another working directory.
- **C — Incorrect.** A soft reset moves the current branch reference while keeping changes staged; it does not create an independent worktree.
- **D — Incorrect.** git clean removes untracked files and directories and can destroy local work; it does not isolate another branch.

**Hint:** Look for Git's feature that lets one repository have multiple checked-out working directories.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | A | Chained comparisons |
| 2 | B | Abstract base classes |
| 3 | A | Vector / __matmul__ |
| 4 | B | pytest xfail strict |
| 5 | A | Git bisect |
| 6 | A, B, D | Two Sum / hash map |
| 7 | True | Big O / hash collisions |
| 8 | A, B, D | Debugging tracebacks |
| 9 | False | Identity vs equality |
| 10 | A | Git worktree |

## Completion checklist

- [ ] I can explain how chained comparisons evaluate operands.
- [ ] I know when an abstract base class is useful.
- [ ] I can map a custom Vector operator to the correct special method.
- [ ] I understand strict expected-failure behavior in pytest.
- [ ] I can use git bisect to find a regression.
- [ ] I can reason about correctness and complexity in one-pass Two Sum.
- [ ] I can distinguish expected and worst-case hash-table complexity.
- [ ] I can read a traceback and follow the call path.
- [ ] I use == for value equality and is for identity.
- [ ] I understand when Git worktrees help isolate parallel work.
