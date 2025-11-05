
# Known Issue Table

| Issue | Type | Line(s) | Description | Fix Approach |
| :--- | :--- | :--- | :--- | :--- |
| Mutable default arg | Bug | 8 | Pylint (W0102): Using `[]` as a default value means it's shared across all calls. | **FIXED:** Changed default to `logs=None` and initialize `logs = []` inside the function. |
| Insecure `eval` | Security | 59 | Bandit (B307): "Use of possibly insecure function... eval." This is a major security risk. | **FIXED:** The `eval()` line was commented out in `main()`. |
| Bare `except` | Bug | 19 | Flake8 (E722) / Pylint (W0702): `except:` catches everything, hiding bugs. | **FIXED:** Replaced bare `except:` with `except KeyError:` to specifically catch missing items. |
| try-except-pass | Bug | 19-20 | Bandit (B110): Silently passing an exception hides bugs. | **FIXED:** Added an error message (`print(...)`) to the `except` block. |
| Invalid Naming | Style | 8, 14, 22... | Pylint (C0103): Function names like `addItem` don't follow Python's `snake_case` style. | **FIXED:** Renamed `addItem` and `removeItem` to `add_item` and `remove_item`.|
| Unused Import | Style | 2 | Flake8 (F401): `logging` is imported but never used. | **FIXED:** The line `import logging` was commented out. |
| Invalid Input Crash | Bug | 15-18 | **(New Fix)** `add_item` would crash with a `TypeError` if `qty` was not a number (e.g., "ten"). | **FIXED:** Added a `try...except TypeError` block to catch the error and print a message. |
| Invalid Input Crash | Bug | 29 | **(New Fix)** `remove_item` would also crash with a `TypeError` if `qty` was not a number. | **FIXED:** Added an `except TypeError` block to catch the error. |
| `KeyError` Crash | Bug | 33 | **(New Fix)** `getQty` would crash with a `KeyError` if called with an item that doesn't exist (e.g., a removed item). | **FIXED:** Changed `return stock_data[item]` to `return stock_data.get(item, 0)`, which safely returns 0. |


# Reflection Q&A

### 1. Which issues were the easiest to fix, and which were the hardest? Why?

* **Easiest:** The easiest issues to fix were generally the Flake8 style violations (like `E302`: expected 2 blank lines) and the most obvious Bandit security warnings (like removing the eval() function). These were easy because they were direct, clear, and had an unambiguous fix (just delete the line or add a blank line).

* **Hardest:** The Pylint warnings were often the hardest. The `W0102`: Dangerous default value (the mutable logs=[] list) was conceptually tricky because it's a non-obvious bug. The `W0603`: Using the global statement was also difficult because fixing it required refactoring the entire program's logic to pass stock_data as a parameter, which was a much more involved change than just fixing one line.

### 2. Did the static analysis tools report any false positives? If so, describe one example.

The tools were mostly accurate, but some warnings could be considered "false positives" in a different context. For example, Bandit is designed to be very strict and might flag things like input() as a potential security risk (`B322`). While it's a valid warning for a web application, in a simple command-line script like this one, it's generally not a high-priority threat. Pylint's complaints about `C0103`: Invalid Naming (wanting snake_case) could also be seen as a low-priority style preference rather than a true "bug" in a small script.

### 3. How would you integrate static analysis tools into your actual software development workflow?

I would integrate these tools in two main places:

* **Local Development:** I would use pre-commit hooks. This is a tool that automatically runs linters (like Flake8 and Pylint) on my code before I'm even allowed to make a commit. This catches and fixes all the style errors and simple bugs on my local machine instantly.

* **Continuous Integration (CI):** I would set up a GitHub Actions (or similar CI) workflow. This workflow would automatically run pylint, bandit, and flake8 on the code every single time someone pushes a new commit or opens a pull request. This ensures that no insecure or buggy code ever gets merged into the main branch, acting as a "security guard" for the whole team.

### 4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?

The improvements were significant:

* **Robustness:** The code is far less likely to crash. By fixing the bare except: and handling specific KeyError and TypeError exceptions, we ensured the program can handle bad input (like strings instead of numbers) or missing items without stopping.

* **Security:** Removing the eval() function (flagged by Bandit) patched a major, critical security vulnerability.

* **Maintainability & Readability:** Fixing the Pylint warnings made the code much cleaner. By adding docstrings, using with open(), and refactoring the global variable, the code is now significantly easier for a new developer to understand, modify, and trust. It's clear what each function does, and the file handling is now safe and standard.