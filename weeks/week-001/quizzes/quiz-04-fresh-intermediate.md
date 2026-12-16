# Python Week 001 — Quiz 4 (Fresh Intermediate Set)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** Single-select, multi-select, true/false

This fresh set preserves the Week 001 focus while avoiding the questions in Quizzes 1–3. Topics include name binding and closures, descriptors and class methods, Vector immutability and reflected operators, pytest parametrization and monkeypatching, Git reflog, Two Sum duplicate handling, complexity analysis, and systematic debugging.

---

## Question 1 — Late binding in closures (Single-select)

What does this code print?

\`\`\`python
functions = []
for value in range(3):
    functions.append(lambda: value)

print([function() for function in functions])
\`\`\`

A. \`[0, 1, 2]\`  
B. \`[2, 2, 2]\`  
C. \`[0, 0, 0]\`  
D. It raises \`NameError\`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** The lambdas do not capture a separate snapshot of the loop variable on each iteration.
- **B — Correct.** Each lambda looks up the same variable when called. The loop has finished, so its final value is 2 for every call.
- **C — Incorrect.** The variable is not frozen at its initial value; name lookup happens when each lambda executes.
- **D — Incorrect.** The name \`value\` is defined in the enclosing scope used by the lambdas and remains available after the loop.

**Hint:** Ask when the free variable is looked up: when the function is created or when it is called.

---

## Question 2 — Class methods and dynamic dispatch (Single-select)

Consider this code:

\`\`\`python
class Base:
    @classmethod
    def build(cls):
        return cls()

class Child(Base):
    pass

item = Child.build()
print(type(item).__name__)
\`\`\`

What is printed?

A. \`Base\`  
B. \`Child\`  
C. \`classmethod\`  
D. \`TypeError\`, because class methods cannot construct instances

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** The method is inherited, but the class argument is not permanently bound to \`Base\`.
- **B — Correct.** Calling the inherited class method through \`Child\` binds \`cls\` to \`Child\`, so \`cls()\` constructs a \`Child\` instance.
- **C — Incorrect.** The decorator controls method binding; it is not the runtime type of the returned object.
- **D — Incorrect.** A class method can construct an instance, and this is a common alternative-constructor pattern.

**Hint:** A class method receives the class through which it was accessed.

---

## Question 3 — Reflected operators (Single-select)

A \`Vector\` class implements \`__mul__\` for \`vector * scalar\`, but does not implement \`__rmul__\`. What is the expected result of evaluating \`3 * vector\`, assuming the scalar type does not know how to multiply by this Vector?

A. Python automatically calls \`vector.__mul__(3)\`  
B. Python automatically calls \`vector.__add__(3)\`  
C. The operation is unsupported and normally raises \`TypeError\`  
D. Python converts the Vector to a list and repeats it three times

**Correct answer: C**

**Option explanations:**
- **A — Incorrect.** The reflected method \`__rmul__\` is the protocol hook for the right operand to handle an operation when the left operand cannot.
- **B — Incorrect.** Addition and multiplication use different special-method protocols.
- **C — Correct.** Without a compatible reflected implementation, and assuming the left operand returns \`NotImplemented\`, Python cannot perform the multiplication and raises \`TypeError\`.
- **D — Incorrect.** Python does not automatically convert an arbitrary user-defined Vector into a list for this operation.

**Hint:** Compare the special methods used for \`vector * scalar\` and \`scalar * vector\`.

---

## Question 4 — Vector value semantics (Multi-select)

A \`Vector\` is intended to behave as an immutable value object. Which design choices support that contract? Select all that apply.

A. Store components in an immutable representation such as a tuple.  
B. Make arithmetic methods return a new Vector rather than modifying the receiver.  
C. Expose the internal mutable list directly so callers can edit components.  
D. Validate constructor input and prevent later reassignment of component storage.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** A tuple prevents in-place changes to the stored sequence of components.
- **B — Correct.** Returning a new value keeps an existing Vector unchanged when arithmetic is performed.
- **C — Incorrect.** Returning an internal list allows external code to mutate the object and breaks the immutable-value contract.
- **D — Correct.** Constructor validation and controlled attribute assignment help preserve the object's invariants after construction.

**Hint:** Consider both mutation through the Vector's own methods and mutation through references exposed to callers.

---

## Question 5 — pytest parametrization (Single-select)

You want to run the same test function against several input/expected-output pairs. Which pytest feature is designed for this?

A. \`@pytest.mark.parametrize\`  
B. \`@pytest.fixture(scope="session")\`  
C. \`pytest.skip()\`  
D. \`@pytest.mark.filterwarnings\`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** \`parametrize\` generates separate test cases from the supplied parameter sets.
- **B — Incorrect.** Fixture scope controls how often a fixture is created, not how test inputs are enumerated.
- **C — Incorrect.** \`skip\` marks a test as skipped rather than generating cases.
- **D — Incorrect.** \`filterwarnings\` configures warning filters and does not parameterize test inputs.

**Hint:** Look for the marker that accepts argument names and a sequence of value sets.

---

## Question 6 — monkeypatch and restoration (True/false)

When a pytest test uses \`monkeypatch.setattr()\` to replace an attribute, pytest restores the original attribute automatically when the monkeypatch fixture's scope ends.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** The fixture records the change and undoes it during teardown, keeping the patch temporary within the fixture's lifetime.
- **B — Incorrect.** Manual restoration is not normally required when the patch is made through the fixture; its teardown handles the restoration.

**Hint:** Think of monkeypatch as a fixture-managed temporary change rather than a permanent assignment.

---

## Question 7 — Git reflog (Single-select)

You accidentally reset a branch pointer and want to find the previous commit position that your local repository had recorded. Which command is most directly useful?

A. \`git reflog\`  
B. \`git clean -fd\`  
C. \`git remote -v\`  
D. \`git diff --cached\`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The reflog records recent movements of references such as \`HEAD\`, which can help locate a commit that is no longer at the branch tip.
- **B — Incorrect.** \`git clean\` removes untracked files and directories; it does not show reference history.
- **C — Incorrect.** This displays configured remote URLs, not local branch-pointer movements.
- **D — Incorrect.** This shows staged content differences, not the history of reference updates.

**Hint:** Look for Git's local log of where references such as HEAD have pointed.

---

## Question 8 — Two Sum with duplicate values (Multi-select)

A hash-map Two Sum implementation scans the array from left to right. For each value, it first checks whether its complement is already in the map and then stores the current value with its index. Which statements are correct? Select all that apply.

A. For \`[4, 4]\` with target \`8\`, the second element can match the first element's stored index.  
B. Storing the current value after checking the complement helps prevent reusing the same position.  
C. A map from value to a single index is sufficient to find a valid pair when the task guarantees at least one solution and only one pair is required.  
D. Duplicate values must always be rejected before the algorithm starts.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** The first \`4\` is stored at index 0; when the second \`4\` is processed, its complement is found at index 0, producing two distinct indices.
- **B — Correct.** The current element is not inserted until after the lookup, so it cannot be paired with itself during that iteration.
- **C — Correct.** The first occurrence of a value can serve as the earlier index; a later matching value can complete the pair. This is enough when any one valid pair is acceptable.
- **D — Incorrect.** Repeated values are valid input and are essential in cases such as \`[4, 4]\` with target \`8\`.

**Hint:** Trace the map after processing the first element, before the second element is examined.

---

## Question 9 — Big O and nested input dimensions (Single-select)

A function receives two independent lists, \`rows\` of length \`m\` and \`columns\` of length \`n\`, and executes:

\`\`\`python
for row in rows:
    for column in columns:
        process(row, column)
\`\`\`

What is the time complexity in terms of both input sizes?

A. \`O(m + n)\`  
B. \`O(m * n)\`  
C. \`O(m²)\`  
D. \`O(log(m + n))\`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Addition would describe separate passes over the two lists, not every pair of one row and one column.
- **B — Correct.** The inner loop runs \`n\` times for each of the \`m\` outer iterations, producing \`m * n\` calls.
- **C — Incorrect.** The two dimensions are independent; the expression is not necessarily quadratic in \`m\` alone.
- **D — Incorrect.** The code visits every pair explicitly, so it cannot be logarithmic in the combined input size.

**Hint:** Count the total number of (row, column) pairs processed.

---

## Question 10 — Debugging mutation and aliasing (True/false)

Given \`original = [[1], [2]]\` and \`copy = original[:]\`, executing \`copy[0].append(9)\` also changes the first nested list visible through \`original\`.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** A slice creates a new outer list but keeps references to the same nested lists. Both outer lists therefore refer to the same object at index 0.
- **B — Incorrect.** The slice does not recursively copy nested lists, so the nested mutation is visible through both references.

**Hint:** Track the identity of the inner list at index 0, not just the identity of the two outer lists.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Closure late binding |
| 2 | B | Class methods / dynamic dispatch |
| 3 | C | Reflected operator protocol |
| 4 | A, B, D | Vector immutability |
| 5 | A | pytest parametrization |
| 6 | True | monkeypatch teardown |
| 7 | A | Git reflog |
| 8 | A, B, C | Two Sum duplicate handling |
| 9 | B | Big O with two input dimensions |
| 10 | True | Debugging / aliasing |

## Completion checklist

- [ ] I can explain late binding in closures.
- [ ] I understand how inherited class methods receive the calling class.
- [ ] I know when Python uses reflected arithmetic methods.
- [ ] I can design a Vector as an immutable value object.
- [ ] I can use pytest parametrization for multiple input cases.
- [ ] I understand automatic restoration by monkeypatch.
- [ ] I can use Git reflog to investigate recent reference movements.
- [ ] I can trace Two Sum with repeated values and distinct indices.
- [ ] I can analyze nested loops over independent input dimensions.
- [ ] I can debug aliasing between shallow-copied nested structures.
