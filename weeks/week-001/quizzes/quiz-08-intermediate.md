# Python Week 001 — Quiz 8 (Intermediate)

**Level:** Intermediate  
**Questions:** 10  
**Formats:** Single-select, multi-select, true/false

This set covers fresh practical scenarios in Python: generator pipelines, `yield from`, context managers, `enumerate` and `zip`, stable sorting, set operations, pathlib, JSON serialization, async/await fundamentals, and test isolation. Each question includes explanations for every option and a hint.

---

## Question 1 — Generator expressions (Single-select)

What does this code print?

```python
numbers = [1, 2, 3, 4]
squares = (n * n for n in numbers)
numbers.append(5)
print(list(squares))
```

A. `[1, 4, 9, 16]`  
B. `[1, 4, 9, 16, 25]`  
C. `[]`  
D. It raises `RuntimeError`

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** The generator expression does not immediately build a separate list of results.
- **B — Correct.** The generator iterates over the list when consumed; the appended element is present by then and is included.
- **C — Incorrect.** Creating a generator does not consume it.
- **D — Incorrect.** Appending to a list before its iterator reaches the end is allowed; this code does not inherently raise an error.

**Hint:** Separate the time the generator expression is created from the time it is iterated.

---

## Question 2 — Generator delegation (Single-select)

What is the purpose of `yield from iterable` inside a generator?

A. It yields the iterable object as one single value.  
B. It delegates yielding values from the iterable to the enclosing generator.  
C. It converts the iterable into a list before yielding.  
D. It starts a new thread to consume the iterable.

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** A plain `yield iterable` would yield the iterable object itself as one value.
- **B — Correct.** `yield from` delegates iteration to the supplied iterable and yields its items from the enclosing generator.
- **C — Incorrect.** Delegation does not require materializing all values in memory.
- **D — Incorrect.** Generator delegation is a language-level iteration feature, not a threading operation.

**Hint:** Compare `yield some_list` with `yield from some_list`.

---

## Question 3 — Context managers (Multi-select)

Which statements about a context manager used with `with` are correct? Select all that apply.

A. The context manager's `__enter__` method is called when entering the block.  
B. Its `__exit__` method is called when leaving the block, including when an exception occurs in the block.  
C. Returning a truthy value from `__exit__` can suppress an exception raised inside the block.  
D. A context manager must always open a file.

**Correct answers: A, B, C**

**Option explanations:**
- **A — Correct.** `__enter__` performs setup and its return value is bound by `as`, if used.
- **B — Correct.** `__exit__` provides the cleanup hook on normal and exceptional exits.
- **C — Correct.** A truthy return from `__exit__` indicates that the exception should be suppressed.
- **D — Incorrect.** Context managers manage many kinds of resources and scopes, not only files.

**Hint:** Think about setup, cleanup, and the exception-suppression contract.

---

## Question 4 — enumerate and zip (Single-select)

You need both the zero-based position and each value while iterating over a list. Which is the most idiomatic choice?

A. `for index, value in enumerate(values):`  
B. `for index in range(values):`  
C. `for value, index in values.items():`  
D. `for index, value in zip(values):`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** `enumerate` yields pairs containing an index and the corresponding value.
- **B — Incorrect.** `range` expects an integer length, not the list itself, and does not directly yield values.
- **C — Incorrect.** Lists do not have a dictionary-style `items()` method.
- **D — Incorrect.** `zip` with one iterable yields one-item tuples; it does not generate indices.

**Hint:** Use the built-in designed specifically to add a counter to an iterable.

---

## Question 5 — Sorting stability (True/false)

Python's built-in `sorted()` is stable: items with equal sort keys retain their original relative order.

A. True  
B. False

**Correct answer: A — True**

**Option explanations:**
- **A — Correct.** Stability means equal-key elements preserve their input order in the sorted result.
- **B — Incorrect.** Python guarantees stable sorting, which is useful for multi-pass sorting by different keys.

**Hint:** Stability concerns the relative order of elements whose keys compare equal.

---

## Question 6 — Set operations (Multi-select)

Given:

```python
a = {"red", "green", "blue"}
b = {"green", "yellow"}
```

Which expressions evaluate to `{"green"}`? Select all that apply.

A. `a & b`  
B. `a.intersection(b)`  
C. `a | b`  
D. `a - b`

**Correct answers: A, B**

**Option explanations:**
- **A — Correct.** `&` computes the intersection: elements present in both sets.
- **B — Correct.** `intersection()` performs the same operation as `&`.
- **C — Incorrect.** `|` computes the union of both sets.
- **D — Incorrect.** `-` returns elements in `a` that are not in `b`, which is `{"red", "blue"}`.

**Hint:** Intersection means common elements; union means all distinct elements.

---

## Question 7 — pathlib (Single-select)

Which expression creates a path to a file named `data.json` inside a directory represented by `base_dir`, using pathlib?

A. `base_dir / "data.json"`  
B. `base_dir + "data.json"`  
C. `Path.join(base_dir, "data.json")`  
D. `base_dir.append("data.json")`

**Correct answer: A**

**Option explanations:**
- **A — Correct.** The `/ ` operator is overloaded by `pathlib.Path` to join path components.
- **B — Incorrect.** A `Path` object is not joined to a string using ordinary string concatenation.
- **C — Incorrect.** `pathlib.Path` does not expose a static `Path.join` method with this signature.
- **D — Incorrect.** Path objects are immutable path values and do not provide list-style `append`.

**Hint:** pathlib overloads a familiar operator to make path composition readable.

---

## Question 8 — JSON serialization (Single-select)

Which Python value is directly supported by the standard library's `json.dumps()` without a custom encoder?

A. A set of integers  
B. A dictionary with string keys and values that are JSON-compatible types  
C. An open file object  
D. An arbitrary instance of a user-defined class

**Correct answer: B**

**Option explanations:**
- **A — Incorrect.** Sets are not part of the JSON data model and are not serialized by default.
- **B — Correct.** A dictionary with string keys and JSON-compatible values can be serialized directly.
- **C — Incorrect.** File handles are runtime resources, not JSON values.
- **D — Incorrect.** Arbitrary class instances need explicit conversion or a custom encoder.

**Hint:** JSON supports objects, arrays, strings, numbers, booleans, and null—not arbitrary Python objects.

---

## Question 9 — async / await (True/false)

Calling an `async def` function directly runs its body to completion immediately and returns the final result.

A. True  
B. False

**Correct answer: B — False**

**Option explanations:**
- **A — Incorrect.** Calling an async function creates a coroutine object; it does not by itself execute the coroutine body to completion.
- **B — Correct.** The coroutine must be awaited or scheduled on an event loop to run.

**Hint:** What object does calling an async function produce?

---

## Question 10 — Test isolation (Multi-select)

A pytest test modifies an environment variable using `monkeypatch.setenv()`. Which statements are correct? Select all that apply.

A. Pytest's `monkeypatch` fixture automatically restores the environment after the test or fixture scope finishes.  
B. The test should normally avoid depending on environment variables left behind by another test.  
C. `monkeypatch.setenv()` permanently changes the operating system environment for future processes.  
D. Using `monkeypatch` can make a test more isolated by controlling its environment.

**Correct answers: A, B, D**

**Option explanations:**
- **A — Correct.** The fixture tracks changes and undoes them during teardown.
- **B — Correct.** Tests should be independent and establish the environment they require.
- **C — Incorrect.** The change applies to the current test process and is reverted by the fixture; it does not permanently configure future processes.
- **D — Correct.** Explicitly setting and restoring environment variables reduces hidden dependencies on the machine running the tests.

**Hint:** Remember that pytest fixtures can manage cleanup automatically.

---

## Answer key

| Question | Correct answer | Topic |
|---|---|---|
| 1 | B | Generator evaluation |
| 2 | B | `yield from` |
| 3 | A, B, C | Context managers |
| 4 | A | `enumerate` |
| 5 | True | Stable sorting |
| 6 | A, B | Set operations |
| 7 | A | pathlib |
| 8 | B | JSON serialization |
| 9 | False | Async / await |
| 10 | A, B, D | pytest / test isolation |

## Completion checklist

- [ ] I can explain when a generator expression evaluates its values.
- [ ] I understand how `yield from` delegates iteration.
- [ ] I can describe the setup and cleanup protocol of a context manager.
- [ ] I can use `enumerate` to access indices and values.
- [ ] I understand stable sorting and equal sort keys.
- [ ] I can use set intersection, union, and difference.
- [ ] I can compose filesystem paths with pathlib.
- [ ] I know which Python values JSON supports by default.
- [ ] I understand that calling an async function creates a coroutine.
- [ ] I can use pytest's monkeypatch fixture to isolate environment-dependent tests.
