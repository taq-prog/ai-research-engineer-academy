# Python Week 001 — Quiz 14 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** 6 single-select, 2 multi-select, 2 true/false  
**Scope:** Python semantics, OOP, Vector class, pytest, Git workflow, Two Sum, Big O and debugging.

A fresh set of intermediate questions. Choose one answer for single-select questions and all correct answers for multi-select questions.

---

## Questions

### 1. Python semantics: evaluation of default arguments (Single-select)

What does this code print?

    def add_item(item, items=[]):
        items.append(item)
        return items

    print(add_item("a"))
    print(add_item("b"))

A. ['a'] followed by ['b']  
B. ['a'] followed by ['a', 'b']  
C. ['a', 'b'] followed by ['a', 'b']  
D. It raises TypeError

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** The default list is not recreated for every call.
- **B — Correct.** Default argument expressions are evaluated once when the function is defined. Both calls mutate the same list, but each returned list is printed immediately, so the first output is ['a'] and the second is ['a', 'b'].
- **C — Incorrect.** The first call's list is printed before the second call appends "b", so its displayed representation contains only "a".
- **D — Incorrect.** Mutating a list default is allowed, although it is often a bug-prone pattern.

**Hint:** Track when the default object is created and when each print evaluates the returned list.

### 2. OOP: abstract properties (Single-select)

A base class should require every concrete subclass to provide a readable name property. Which declaration expresses this requirement using Python's abstract base class machinery?

A. Apply @property and @abstractmethod to the getter  
B. Apply @staticmethod followed by @property  
C. Apply @final followed by @property  
D. Define __repr__ in the base class

**Correct answer: A**

**Option explanations:**
- **A — Correct.** An abstract property is commonly declared with @property and @abstractmethod; concrete subclasses must implement the abstract attribute before they can be instantiated.
- **B — Incorrect.** A static method and a property serve different access patterns; this does not declare an abstract property.
- **C — Incorrect.** final is a typing-oriented marker and does not declare an abstract requirement.
- **D — Incorrect.** __repr__ controls representation and does not require subclasses to provide a name property.

**Hint:** Combine the property descriptor with the abstract-method mechanism.

### 3. Python semantics: shallow copy of nested containers (Single-select)

What does this code print?

    import copy

    original = {"scores": [10, 20]}
    cloned = copy.copy(original)
    cloned["scores"].append(30)
    print(original["scores"])

A. [10, 20]  
B. [10, 20, 30]  
C. [30]  
D. It raises TypeError

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** A shallow copy duplicates only the outer dictionary; it does not recursively copy the nested list.
- **B — Correct.** Both dictionaries refer to the same nested list, so appending through cloned is visible through original.
- **C — Incorrect.** The existing list elements are not removed by append.
- **D — Incorrect.** The operation is valid because the nested value is a mutable list.

**Hint:** Draw the object references: are there one or two list objects after copy.copy()?

### 4. Vector class: scalar division (Single-select)

A custom Vector should support division by a non-zero scalar, returning a new Vector and leaving the original unchanged. Which special method implements vector / scalar?

A. __floordiv__  
B. __truediv__  
C. __divmod__  
D. __rtruediv__

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** __floordiv__ implements the floor-division operator //.
- **B — Correct.** __truediv__ implements true division with /; the method can construct and return a new Vector without mutating self.
- **C — Incorrect.** __divmod__ supports the built-in divmod() operation.
- **D — Incorrect.** __rtruediv__ is the reflected operation for an expression where the Vector is on the right, such as scalar / vector.

**Hint:** Distinguish / from //, and pay attention to which operand is the Vector.

### 5. pytest: testing raised exceptions (Single-select)

A function should reject a negative age by raising ValueError. Which test correctly verifies both the exception type and part of its message?

A. Use pytest.raises(ValueError, match="negative") as a context manager around create_user(-1).  
B. Use pytest.warns(ValueError, match="negative") around create_user(-1).  
C. Assert pytest.raises(create_user(-1)) equals ValueError.  
D. Call pytest.fail(ValueError, match="negative").

**Correct answer: A**

**Option explanations:**
- **A — Correct.** pytest.raises is a context manager for expected exceptions, and match checks the exception message using a regular expression.
- **B — Incorrect.** pytest.warns checks warnings, not exceptions.
- **C — Incorrect.** pytest.raises must wrap the code that is expected to raise; this expression has the wrong usage.
- **D — Incorrect.** pytest.fail unconditionally fails a test; it does not assert that a function raises a particular exception.

**Hint:** Use the pytest helper designed for exceptions and place the call inside its context manager.

### 6. pytest: fixture scope and sharing (Multi-select)

A database fixture is configured with scope="module". Which statements are correct? Select all that apply.

A. The fixture is created at most once for each test module during a test run, subject to parametrization and fixture lifecycle rules.  
B. Every test function always receives a brand-new database instance from this fixture.  
C. Tests using the fixture in the same module can share the fixture's returned object.  
D. The fixture's teardown runs after the module-scoped fixture is no longer needed.

**Correct answers: A, C, D**

**Option explanations:**
- **A — Correct.** Module scope gives the fixture a lifetime associated with a test module; parametrized fixture instances can affect the exact number of setups.
- **B — Incorrect.** Function scope, not module scope, is the usual choice when every test needs a fresh fixture instance.
- **C — Correct.** Tests in that module may receive the same fixture instance, so mutations can leak between tests if the fixture is not designed carefully.
- **D — Correct.** Pytest finalizes the fixture when its scope ends and it is no longer needed.

**Hint:** Compare the lifetime of a module-scoped fixture with a function-scoped fixture.

### 7. Git workflow: reset modes (True / False)

After git reset --soft HEAD~1, the branch moves back one commit, but the changes introduced by that commit remain staged in the index.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** A soft reset moves HEAD while leaving both the index and working tree unchanged, so the reverted commit's changes remain staged.
- **B — Incorrect.** This describes the behavior of a soft reset; --mixed would reset the index, and --hard would also reset the working tree.

**Hint:** Remember the three reset modes by what they change: commit reference, index, and working tree.

### 8. Big O: nested loops with a shrinking bound (Single-select)

Consider this code:

    for i in range(n):
        for j in range(i, n):
            do_constant_work()

How many times is the inner body executed asymptotically?

A. O(n)  
B. O(log n)  
C. O(n²)  
D. O(n³)

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** The inner loop runs multiple times for each outer-loop iteration; it is not a single linear pass.
- **B — Incorrect.** There is no repeated halving or logarithmic search process.
- **C — Correct.** The total number of executions is n + (n-1) + ... + 1 = n(n+1)/2, which is O(n²).
- **D — Incorrect.** There are only two nested loop levels, and the total sum is quadratic, not cubic.

**Hint:** Write out the inner-loop counts for the first few values of i and sum them.

### 9. Two Sum: safe handling of no solution (Multi-select)

A Two Sum implementation is required to return either a pair of indices or None. Which practices make the implementation robust? Select all that apply.

A. Check the complement map before inserting the current value, so one element cannot be paired with itself.  
B. Return None after the loop if no valid pair was found.  
C. Return [0, 0] as a sentinel because it is a valid-looking pair of integers.  
D. Write a test for an input containing no valid pair.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** Looking up the complement before inserting the current value prevents using the same occurrence twice, including when a value is half the target.
- **B — Correct.** An explicit return matches the stated API contract and avoids an accidental implicit None being the only documentation of behavior.
- **C — Incorrect.** [0, 0] can be mistaken for a valid answer and violates the specified return contract.
- **D — Correct.** A no-solution test verifies an important edge case and protects the promised return behavior.

**Hint:** Consider both the algorithm's invariant and the public return contract.

### 10. Debugging: traceback chaining (True / False)

When an exception is raised while handling another exception, Python can display both exceptions in a chained traceback, helping show the original failure and the later failure.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Python preserves exception context by default when a new exception is raised during handling of another; explicit exception chaining with raise NewError(...) from exc can make the relationship clear.
- **B — Incorrect.** Tracebacks can include both the later exception and the earlier exception context rather than showing only the final exception.

**Hint:** Think about the traceback section that says one exception occurred during the handling of another.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Mutable default argument |
| 2 | A | Abstract property |
| 3 | B | Shallow copy / aliasing |
| 4 | B | Vector / true division |
| 5 | A | pytest.raises and match |
| 6 | A, C, D | Fixture module scope |
| 7 | True | Git reset --soft |
| 8 | C | Big O / triangular sum |
| 9 | A, B, D | Two Sum edge cases and contract |
| 10 | True | Exception traceback chaining |

## Completion checklist

- [ ] I can explain when Python evaluates default argument expressions.
- [ ] I know how to declare an abstract property.
- [ ] I can reason about nested mutable objects after a shallow copy.
- [ ] I can implement non-mutating true division for a Vector.
- [ ] I can test exception types and messages with pytest.
- [ ] I understand fixture reuse and teardown at module scope.
- [ ] I can distinguish the effects of Git reset modes.
- [ ] I can derive a quadratic loop count from a summation.
- [ ] I handle Two Sum's no-solution case according to its API contract.
- [ ] I can interpret chained exceptions in a traceback.
