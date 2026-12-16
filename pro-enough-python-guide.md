# The "Pro Enough" Guide to Python

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! If you're a student or an early-career engineer, Python has probably already found you. It's the language in the data-science class, the glue script a teammate wrote to rename 4,000 files, the test harness on the hardware bench, the notebook behind the machine-learning demo, and the thing your friend says you should "just learn first." It reads almost like pseudocode, which makes it easy to start and easy to write badly. This guide is about the gap between those two.

You don't need to memorize the language reference or know how the bytecode compiler works. You need to be **Pro Enough**: able to set Python up without wrecking your machine, write code a colleague can read, find out *why* something broke instead of guessing, and turn a quick script into a small tool other people can install and trust. That means knowing the language well, but it also means knowing the tools working engineers use every day in 2026: **uv** for Python versions, environments and packages, **ruff** for linting and formatting, a **type checker**, and **pytest**.

The guide is laid out the way you'll actually use it. **Part 1** gets Python installed properly and shows you where code lives and runs. **Part 2** is the language itself, from names and types to generators and decorators, with the traps called out. **Part 3** is the professional toolbelt: type hints, linting, testing, the standard library, HTTP, concurrency and performance. **Part 4** is one running project, **"tallyho"**: a web-server log analyzer that grows from a 25-line script into a tested, typed, linted package with a config file, a SQLite cache, an HTTP fetch and a `--json` mode, installed with `uv tool install`. Every line of its code is in the repo, its 34 tests pass, and the output shown is real. **Part 5** covers data work, automation and security, and **Part 6** is the "My Python is broken, now what?" playbook. The appendices are a cheat sheet, a glossary, a reading list, and answers to every exercise.

**Prerequisites:** you can use a computer and have opened a terminal before. If the terminal still feels foreign, *The "Pro Enough" New User's Guide to Linux* gets you comfortable in an afternoon. No prior programming is strictly required, but you'll move faster if you've written a loop in any language.

*Last updated: December 2026. Python itself changes slowly and predictably (one feature release every October), but the tooling around it (uv, ruff, type checkers, editor extensions) moves fast, so double-check version numbers and command flags against the current docs.*

---

## Part 1: Getting Set Up

### 1. Why Python? (And the 90-Second History Lesson)

#### Why You'll Actually Use It

Python is the second-best language for almost everything, and that turns out to be a superpower. It's rarely the fastest or the most rigorous choice, but it's very often the quickest route from "I have a problem" to "the problem is solved and someone else can read how." Here's where you'll meet it:

- **Automation and glue:** renaming files, calling APIs, moving data between systems, generating reports. If a Bash script grows past a page or needs real data structures, Python is the usual next step.
- **Data and science:** NumPy, pandas, polars, SciPy, matplotlib and Jupyter are the default toolkit in labs, finance, and analytics teams.
- **Machine learning and AI:** PyTorch, JAX and almost every model-training and inference stack is driven from Python, even though the heavy math runs in C++, CUDA or Rust underneath.
- **Web back ends and APIs:** Django, Flask and FastAPI power a great many web back ends and APIs.
- **Testing and hardware:** test benches, lab instruments, Raspberry Pi projects and MicroPython on microcontrollers.
- **Tooling:** build scripts, CI helpers, code generators, and the command-line tools you install every week.

#### Where It Fits Next to the Other Languages in This Series

Python is not the right tool for everything, and a pro knows when to reach for something else. Here's the honest map:

| Language | Reach for it when... | Python's relationship to it |
| :--- | :--- | :--- |
| **Bash** | You're chaining existing commands, a few lines long | When the script needs data structures, error handling or tests, switch to Python (*The "Pro Enough" Guide to Bash Scripting*) |
| **JavaScript / TypeScript** | It runs in a browser, or you're in the Node ecosystem | Python owns data and back-end scripting; JS owns the browser (*The "Pro Enough" Guide to JavaScript*) |
| **C** | You need total control of memory and hardware, or you're writing a library everyone links against | CPython itself is written in C; Python calls C libraries constantly (*The "Pro Enough" Guide to C*) |
| **Rust** | You need speed *and* safety, or you're writing a tool that ships as one binary | Many modern Python tools (uv, ruff, polars, pydantic-core) are written in Rust; PyO3 lets you write Python modules in Rust (*The "Pro Enough" Guide to Rust*) |

The pattern to notice: Python is often the **steering wheel**, and fast compiled code is the **engine**. You write the logic in Python, and libraries hand the heavy lifting to C, C++ or Rust. That's why "Python is slow" is both true and, for most real work, beside the point. We'll measure exactly how true in Section 21.

#### The 90-Second Origin Story

1. **1989, the Netherlands:** Guido van Rossum, a programmer at the CWI research institute in Amsterdam, starts a hobby project over the Christmas holidays: a scripting language that's easier to read than C and more capable than shell scripts. He names it after *Monty Python's Flying Circus*, not the snake (which is why the docs are full of spam and eggs).
2. **1991:** The first public release (0.9.0) already has classes, exceptions, functions and the core types you'll use today.
3. **2000, Python 2.0:** List comprehensions, garbage collection for reference cycles, and a more open, community-driven development process.
4. **2008, Python 3.0:** A deliberate break to fix early design mistakes, most famously by making text (Unicode `str`) and raw bytes (`bytes`) separate types. The migration took over a decade; Python 2 was officially retired on January 1, 2020. You will still occasionally find Python 2 code online. Don't copy it.
5. **2018:** Guido steps down as "Benevolent Dictator For Life"; an elected five-person Steering Council now decides big language changes, which are proposed as **PEPs** (Python Enhancement Proposals).
6. **Today:** One feature release every October, each supported for five years. **Python 3.15** came out on October 9, 2026, and the current bug-fix release at the time of writing is 3.15.2. Recent releases have focused on speed (an experimental JIT compiler), better error messages, and an optional **free-threaded** build without the Global Interpreter Lock (Section 20).

> [!NOTE]
> **"Python" usually means CPython**, the reference implementation written in C and published at python.org. Others exist (PyPy, a fast JIT-compiled implementation; MicroPython for microcontrollers; GraalPy on the JVM), but everything in this guide uses CPython.

> **Try It Yourself (3 mins):** Open a terminal and type `python3 --version` (or `py --version` on Windows). Write down what you get, even if it's "command not found." You'll fix it in the next section, and Section 34 will explain why one machine can have five different answers to this question.

### 2. Installing Python Properly in 2026

Most "Python is broken" stories start here: someone installs packages into the copy of Python that their operating system depends on, or has three Pythons and no idea which one runs. Ten minutes of care now saves hours later.

#### The Options, Honestly Compared

| Source | What it is | Good for | Watch out for |
| :--- | :--- | :--- | :--- |
| **System Python** (`/usr/bin/python3` on Linux and macOS) | The copy your OS ships for its own tools | Running OS scripts | It's often old, and installing packages into it can break your OS. Leave it alone. |
| **python.org installers** | The official builds for macOS and Windows | A single, standard install | You manage upgrades and multiple versions yourself |
| **Windows: Python install manager** | python.org's newer Windows installer (also in the Microsoft Store), driven by the `py` command | Windows users | `py install 3.15`, `py list`; the classic `.exe` installer is being phased out |
| **Homebrew** (`brew install python`) | macOS/Linux package manager's build | Tools that Homebrew itself needs | Homebrew upgrades it when *it* wants to, which can break your virtual environments; `brew info python` shows which version it points to |
| **Linux package manager** (`apt install python3`) | Your distro's build | Servers, containers | Version is fixed per distro release; pip installs into it are blocked by design |
| **uv-managed Python** (`uv python install`) | Standalone builds downloaded and managed by uv | Development: any version, side by side, per project | It's a separate copy from your system Python, which is the point |
| **pyenv** | The classic version manager that compiles Python from source | Older setups you'll inherit | Works fine; slower to install, and uv now covers the same job |

**The Pro Enough recommendation:** install **uv** once, let it manage Python versions for your projects, and never `pip install` into the system Python. If you also want a "just type `python3`" install for quick experiments, the python.org installer (or the Windows install manager) is a fine, boring choice.

#### Installing uv

uv is a fast, all-in-one Python project and package manager written in Rust by Astral (the company behind ruff and the ty type checker, acquired by OpenAI in 2026; the tools remain open source). It replaces a stack of older tools: pip, venv, pip-tools, pipx and pyenv. Install it with the official standalone installer:

```bash
# macOS and Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Or with a package manager you already use:
brew install uv
winget install --id=astral-sh.uv -e
```

> [!CAUTION]
> **Piping a script from the internet into your shell runs whatever that server sends.** It's the documented install method and astral.sh is the real source, but get in the habit of checking the domain carefully, and prefer your package manager when you have one. Section 32 has more on supply-chain safety.

Open a new terminal so your `PATH` picks it up, then:

```bash
uv --version
uv python install 3.15          # download a managed CPython 3.15
uv python list --only-installed # what uv has on this machine
```

```text
$ uv python install 3.14
Installed Python 3.14.10 in 1.96s
 + cpython-3.14.10-macos-aarch64-none (python3.14)
```

`uv self update` upgrades uv itself when you installed it with the standalone installer.

#### What's New in Recent Pythons (and What It Means for You)

You don't need to track every release, but it helps to know what changed recently so tutorials make sense:

| Version | Released | Headline changes you'll notice |
| :--- | :--- | :--- |
| **3.12** | Oct 2023 | Much better error messages, f-strings that can contain any expression, `type` statement for type aliases |
| **3.13** | Oct 2024 | A new interactive REPL with colors and multi-line editing; the first experimental free-threaded build and JIT |
| **3.14** | Oct 2025 | Free-threaded build becomes officially supported (still optional); template strings (`t"..."`); annotations evaluated lazily; `compression.zstd` |
| **3.15** | Oct 2026 | `lazy import` for faster startup; a built-in `frozendict`; UTF-8 as the default text encoding everywhere; Tachyon, a sampling profiler (`profiling.sampling`); a much-improved (still experimental) JIT; a stable ABI for free-threaded extensions |

Two points to take away. First, **UTF-8 is now the default encoding** on every platform in 3.15, which removes a whole class of Windows bugs, but you should still write `encoding="utf-8"` explicitly so your code works on older versions too (Section 12). Second, the **free-threaded build** (`python3.15t`) is real and supported, but it's a separate, optional build; the normal `python3.15` still has the GIL. Section 20 measures the difference.

Python versions get five years of support, and 3.10 reached end of life on October 1, 2026. For new projects, use 3.13 or newer; this guide's code runs on 3.12 and up and was tested on 3.15.2.

> **Try It Yourself (5 mins):** Install uv, then run `uv python install 3.15` and `uv run --python 3.15 python -c "import sys; print(sys.version)"`. Then try `uv run --python 3.15t python -c "import sys; print(sys._is_gil_enabled())"`. What does each print, and what does the second one tell you?

### 3. Virtual Environments, pip and uv: Who Installs What, Where

Here is the single most useful mental model in practical Python: **a virtual environment is a folder that holds one project's private set of packages, plus a pointer to the Python that runs them.** Each project gets its own, so project A can use `requests` 2.34 while project B is stuck on 2.28, and neither touches your system Python.

Think of the Python interpreter as a kitchen and packages as ingredients. A virtual environment is a labeled pantry shelf for one recipe. You can have as many shelves as you like, they share the same stove, and throwing a shelf away never damages the kitchen.

```mermaid
flowchart TD
    I["Python interpreter (uv-managed 3.15)"] --> A["project-a/.venv"]
    I --> B["project-b/.venv"]
    A --> A1["requests 2.34, pytest 9"]
    B --> B1["requests 2.28, pandas 3.1"]
    S["System Python (/usr/bin/python3)"] --> OS["OS tools only: don't install here"]
```

#### The Classic Way: venv and pip

It's worth doing this by hand once so you know what uv automates. `venv` ships with Python; `pip` is the standard package installer.

```bash
mkdir venvdemo && cd venvdemo
python3 -m venv .venv            # create the environment in ./.venv
source .venv/bin/activate        # macOS/Linux (Windows: .venv\Scripts\activate)
which python                     # now points inside .venv
python -m pip install requests   # installs into .venv only
python -m pip list
deactivate                       # back to normal
```

```text
$ which python
/home/sam/venvdemo/.venv/bin/python
$ python -m pip list
Package            Version
------------------ ----------
certifi            2026.11.20
charset-normalizer 3.5.3
idna               3.21
pip                26.3
requests           2.34.2
urllib3            2.8.0
```

Look inside `.venv` and you'll find a `bin/` (or `Scripts\` on Windows) with a `python` link, a `lib/python3.15/site-packages/` holding the installed packages, and a small `pyvenv.cfg` that records which real interpreter it points to. "Activating" does nothing magic: it just puts `.venv/bin` at the front of your `PATH` so `python` finds that copy first.

Two habits from this:

- **Always `python -m pip`, never bare `pip`.** It guarantees pip installs into the same Python you'll run. Bare `pip` can belong to a different interpreter entirely.
- **Never commit `.venv` to Git.** It's rebuilt from your dependency list; add it to `.gitignore`.

#### The "externally managed" Error (and Why It's Your Friend)

Try to `pip install` into a Python that a package manager owns, and modern systems refuse:

```text
$ python3 -m pip install requests
error: externally-managed-environment

× This environment is externally managed
╰─> This Python installation is managed by uv and should not be modified.
```

On Debian or Ubuntu the message mentions `apt` instead, and on macOS Homebrew's Python says the same thing in its own words. This is **PEP 668** working as designed: it stops you from breaking the Python your OS or tool depends on. The fix is a virtual environment, not the `--break-system-packages` flag the message mentions.

#### The Modern Way: uv Does All of That

uv wraps the same ideas (it creates a real `.venv` folder you can inspect) but manages it for you:

```bash
uv init hello            # new project: pyproject.toml, .python-version, README, src/hello/
cd hello
uv add requests          # record the dependency AND install it into .venv
uv run hello             # run the project's command inside its environment, no activation
uv lock                  # write uv.lock: exact versions of everything, for reproducibility
uv sync                  # make .venv match the lock file exactly (e.g. after git pull)
```

```text
$ uv run hello
Hello from hello!
```

Since uv 0.12, `uv init` makes a small installable package (code in `src/hello/__init__.py`, a `hello` command wired up in `pyproject.toml`); `uv init --no-package` gives you the older single `main.py` layout instead. It also runs `git init` for you if Git is installed.

| Job | Classic tools | uv |
| :--- | :--- | :--- |
| Install a Python version | python.org, pyenv | `uv python install 3.15` |
| Create an environment | `python -m venv .venv` | automatic (or `uv venv`) |
| Add a dependency | `pip install x` + edit `requirements.txt` | `uv add x` |
| Reproducible installs | `pip-tools` / `pip freeze` | `uv.lock` + `uv sync` |
| Run a command in the env | activate, then run | `uv run <cmd>` |
| Install a CLI tool globally | `pipx install x` | `uv tool install x` |
| Run a tool once without installing | `pipx run x` | `uvx x` |
| A pip-compatible interface | `pip install ...` | `uv pip install ...` |

Two more uv features you'll use constantly:

```bash
# One-off script with dependencies, no project at all:
uv run --with requests --with rich my_script.py

# Run a tool in a throwaway environment:
uvx ruff check .
```

And a quietly brilliant one: a single-file script can declare its own dependencies in a special comment block (**PEP 723 inline script metadata**), and `uv run` will build an environment for it on the fly. `uv add --script fetch.py requests` writes the block for you:

```python
# /// script
# requires-python = ">=3.15"
# dependencies = [
#     "requests>=2.34.2",
# ]
# ///
import requests

print(requests.get("https://example.com", timeout=10).status_code)
```

```text
$ uv run fetch.py
200
```

That's the perfect format for a useful script you want to email to a colleague: one file, no setup instructions.

> [!TIP]
> **Can't decide between pip and uv?** Learn what pip and venv do (you just did), then use uv for your own work. When you join a team, use whatever their README says. Both produce ordinary virtual environments, so the knowledge transfers.

> **Try It Yourself (5 mins):** Make a throwaway project with `uv init /tmp/shelf && cd /tmp/shelf && uv add requests`. Then answer from the files alone: which version of `requests` did you get (check `uv.lock`), and which Python does the environment use (check `.venv/pyvenv.cfg`)? Delete the folder when you're done; nothing else on your machine changed.

### 4. The REPL, Scripts, Editors and Notebooks

There are four places Python code runs day to day, and each has a job.

#### The REPL: Your Calculator and Microscope

Type `python3` (or `uv run python`) with no arguments and you get the **REPL** (Read-Eval-Print Loop). Since 3.13 it has colors, multi-line editing and history out of the box.

```python
>>> 7 * 6
42
>>> name = "tallyho"
>>> name.upper()
'TALLYHO'
>>> help(str.split)        # built-in docs; press q to quit
>>> dir(name)[:5]          # what can this object do?
['__add__', '__class__', '__contains__', '__delattr__', '__dir__']
>>> _                       # the last result
['__add__', '__class__', '__contains__', '__delattr__', '__dir__']
```

Use the REPL to *check* things: what does this function return, what type is this, does this regex match? Three tools make it a microscope: `type(x)`, `dir(x)` and `help(x)`. Exit with `exit()` or Ctrl+D (Ctrl+Z then Enter on Windows).

#### Scripts: Code You Run Again

Anything you'll run twice belongs in a `.py` file:

```python
# greet.py
import sys

name = sys.argv[1] if len(sys.argv) > 1 else "world"
print(f"Hello, {name}!")
```

```text
$ python3 greet.py Priya
Hello, Priya!
```

`python3 -i greet.py` runs the script and then drops you into the REPL with its variables still alive, which is a handy debugging trick.

#### Editors: VS Code (or PyCharm)

The editor most Python developers use is **Visual Studio Code** with Microsoft's **Python** extension, which brings in **Pylance** (completion and type checking, built on the Pyright engine) and a debugger. Point it at your project's `.venv` with the "Python: Select Interpreter" command and everything (completion, the debugger, the test explorer) uses your project's packages. Add the **Ruff** extension for format-on-save.

**PyCharm** from JetBrains is the other big option: a full IDE with superb refactoring and debugging. Since 2025 it ships as one product with a free core tier (the old separate Community Edition was retired) and paid Pro features. Either is a fine choice; pick one and learn its debugger.

#### Notebooks: Jupyter for Exploration

A **Jupyter notebook** mixes code cells, their output (including charts) and notes in one document. It's ideal for exploring data and terrible for code you want to reuse or test. Start one in any project:

```bash
uv run --with jupyterlab jupyter lab
```

VS Code and PyCharm can open `.ipynb` files directly too. The professional habit: **explore in a notebook, then move the code that works into a module** (Part 4 shows what that module grows into).

| Where | Best for | Not for |
| :--- | :--- | :--- |
| REPL | Checking one thing fast | Anything you'll need tomorrow |
| Script / module | Code you run again, test and share | Exploratory poking |
| Notebook | Exploring data, teaching, charts | Production code, version control diffs |
| Editor + debugger | Writing and stepping through real code | Nothing; you'll live here |

> **Try It Yourself (5 mins):** In the REPL, find out (without searching the web) what `"a,b,,c".split(",")` returns, and what `help(str.split)` says the `maxsplit` parameter does. Then predict and check `"a,b,,c".split(",", 1)`.

## Part 2: The Language

### 5. Names, Values and Types

Every bug you'll ever chase in Python is easier once this one idea clicks: **variables in Python are names attached to objects, not boxes that hold values.** `x = 5` doesn't put 5 into a box called `x`; it creates (or finds) an integer object 5 and sticks a name tag `x` on it. Two names can be stuck on the same object, and that's where surprises come from.

![Two diagrams: on the left, names a and b both point at one list object that now holds 1, 2, 3; on the right, x points at int 5 while y, after y = y + 1, points at a new int 6.](figures/fig01_names_objects.svg)

*Figure 1. Names are labels. Mutating a shared list changes what both names see; "changing" an int really re-points the name at a new object.*

```python
a = [1, 2]
b = a            # b is a second name for the SAME list
b.append(3)
print(a, a is b) # [1, 2, 3] True   <- a changed too!

c = list(a)      # an actual copy
c.append(4)
print(a, c, a is c, a == [1, 2, 3])
# [1, 2, 3] [1, 2, 3, 4] False True
```

Two different questions hide in there:

- **`a == b`**: do they have equal *values*?
- **`a is b`**: are they the *same object*? Use `is` only for `None` (and `True`/`False`): `if x is None:`.

#### Mutable vs Immutable

Some objects can change in place (**mutable**): lists, dicts, sets, most of your own classes. Others never change (**immutable**): ints, floats, strings, tuples, `frozenset`, and the new `frozendict` in 3.15. "Changing" an immutable object really makes a new one and re-points the name. That's why `y = y + 1` never affects `x`, but `b.append(3)` affects `a`. When a function receives a list, it receives the *same* list, not a copy (Section 9 shows the trap this causes).

#### The Built-in Types You'll Use Every Day

```python
print(type(42), type(4.2), type("42"), type(True), type(None))
# <class 'int'> <class 'float'> <class 'str'> <class 'bool'> <class 'NoneType'>
```

| Type | Example | Notes |
| :--- | :--- | :--- |
| `int` | `42`, `1_000_000`, `0xff` | Unlimited size: `10**30 + 1` is exact. Underscores are just for readability. |
| `float` | `3.14`, `1e-9` | 64-bit IEEE 754, so `0.1 + 0.2` is `0.30000000000000004` |
| `bool` | `True`, `False` | A subclass of `int`: `True + True == 2` (cute, don't rely on it) |
| `str` | `"hi"`, `'hi'` | Immutable Unicode text (Section 6) |
| `None` | `None` | "No value here." Functions without `return` return `None`. |

Arithmetic has two division operators, which trips everyone once:

```python
print(7 / 2, 7 // 2, 7 % 2, 2 ** 10, -7 // 2)
# 3.5 3 1 1024 -4      (// floors toward minus infinity, so -7 // 2 is -4)
```

And floats are binary fractions, so compare them with tolerance, and use `Decimal` for money:

```python
import math
from decimal import Decimal

print(0.1 + 0.2 == 0.3)                  # False
print(math.isclose(0.1 + 0.2, 0.3))      # True
print(Decimal("0.10") + Decimal("0.20")) # 0.30
```

#### Truthiness and Conversions

Every object is "truthy" or "falsy" in an `if`. Falsy: `False`, `None`, `0`, `0.0`, empty string `""`, and empty containers (`[]`, `{}`, `set()`). Everything else is truthy, including the string `"0"`:

```python
print(int("42") + 1, float("3.5"), str(99) + "!", bool(""), bool("0"), bool([]))
# 43 3.5 99! False True False
```

Python is **dynamically typed** (names don't have types; objects do) and **strongly typed** (it won't silently turn `"3" + 4` into 7 or `"34"`; it raises `TypeError`). Section 15 adds optional type *hints* on top so tools can catch mistakes before you run anything.

> **Try It Yourself (5 mins):** Predict, then check in the REPL: (a) after `x = [0] * 3; y = x; y[0] = 9`, what is `x`? (b) after `s = "abc"; t = s; t = t + "d"`, what is `s`? (c) `-9 // 4` and `-9 % 4`. (d) `bool(" ")`.

### 6. Strings, f-strings and Bytes

Most real programs spend their time shuffling text: log lines, file names, CSV fields, JSON, user input. Python's `str` is a sequence of Unicode characters, immutable, with a large toolkit of methods.

#### Indexing, Slicing and the Everyday Methods

```python
s = "Hello, Pro Enough"
print(len(s), s[0], s[-1], s[7:10])  # 17 H h Pro
print(s.lower())                     # hello, pro enough
print(s.split(", "))                 # ['Hello', 'Pro Enough']
print("-".join(["a", "b", "c"]))     # a-b-c
print("  padded  ".strip())          # padded
print("tallyho".startswith("tally"), "py" in "python")  # True True
print(s.replace("Pro Enough", "world"))                 # Hello, world
```

Slicing is `s[start:stop:step]`, with `stop` excluded, and negative numbers count from the end. It works identically on lists and tuples, so learn it once: `s[:3]` is the first three, `s[-3:]` the last three, `s[::-1]` reversed.

Since strings are immutable, every method returns a *new* string. Building a big string with `+=` in a loop is slow; collect pieces in a list and `"".join(pieces)` at the end.

#### f-strings: Formatting Done Right

Put an `f` before the quotes and anything in `{braces}` is evaluated. After a colon comes a **format spec** that controls width, alignment, separators and precision:

```python
name, score, ratio = "Priya", 1234567, 0.8765
print(f"{name:>8}|{score:,}|{ratio:.1%}|{score:>12_}|{ratio=}")
#    Priya|1,234,567|87.6%|   1_234_567|ratio=0.8765
print(f"{3.14159:.2f} {255:x} {255:08b} {'left':<6}|")
# 3.14 ff 11111111 left  |
```

The `{ratio=}` form prints the expression *and* its value, a lifesaver for quick debug prints. You'll still see older styles in the wild (`"%s" % x` and `"{}".format(x)`); they work, but f-strings are clearer. Python 3.14 added **template strings** (`t"..."`), which look like f-strings but produce a `Template` object instead of a finished string, so a library can safely escape the inserted values (for HTML or SQL, say). You won't need them on day one; just recognize the `t` prefix when you see it.

#### Escapes and Raw Strings

Backslash starts an escape (`\n` newline, `\t` tab). For Windows paths and regular expressions, a **raw string** `r"..."` turns escapes off: `r"C:\new\table"` stays exactly as typed. Triple quotes (`"""..."""`) make multi-line strings and docstrings.

#### str vs bytes: The Encoding Boundary

Text inside your program is `str`. Files, network sockets and hashes deal in **bytes**. Converting between them is *encoding* (`str` to `bytes`) and *decoding* (`bytes` to `str`), and the standard encoding is **UTF-8**:

```python
data = "café ☕".encode("utf-8")
print(data, len(data), len("café ☕"))
# b'caf\xc3\xa9 \xe2\x98\x95' 9 6     <- 6 characters, 9 bytes
print(data.decode("utf-8"))           # café ☕
data.decode("ascii")
# UnicodeDecodeError: 'ascii' codec can't decode byte 0xc3 in position 3:
#   ordinal not in range(128)
```

The rule that prevents nearly every encoding bug: **decode at the edges, work in `str` inside, encode at the edges, and always say which encoding.** When you see a `UnicodeDecodeError`, it means some bytes weren't in the encoding you claimed (Section 34 covers the fix).

> **Try It Yourself (5 mins):** Given `line = "203.0.113.66 - - [01/Dec/2026:03:12:09 +0000] \"POST /login HTTP/1.1\" 401 120"`, use only `split` and slicing to pull out (a) the IP address, (b) the path `/login`, (c) the status as an `int`. Then print `f"{ip:<15} {status:>4}"`.

### 7. Lists, Tuples, Dicts and Sets

Four built-in containers cover the vast majority of data structures you'll need. Choosing the right one is half of writing clear Python.

| Container | Literal | Ordered? | Mutable? | Lookup by | Reach for it when... |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `list` | `[1, 2, 3]` | yes | yes | position | a sequence that grows or changes |
| `tuple` | `(1, 2, 3)` | yes | no | position | a fixed record: `(x, y)`, returning several values |
| `dict` | `{"a": 1}` | insertion order | yes | key | mapping names or IDs to values |
| `set` | `{1, 2, 3}` | no | yes | membership | uniqueness, fast `in`, set math |

#### Lists and Tuples

```python
langs = ["python", "rust", "c"]
langs.append("bash")
langs.insert(0, "js")
print(langs, langs[1:3], len(langs))
# ['js', 'python', 'rust', 'c', 'bash'] ['python', 'rust'] 5
langs.sort()                         # in place, returns None
print(langs, sorted(langs, key=len)) # sorted() returns a NEW list
# ['bash', 'c', 'js', 'python', 'rust'] ['c', 'js', 'bash', 'rust', 'python']
```

Tuples shine with **unpacking**, which you'll use constantly:

```python
point = (3, 4)
x, y = point
first, *rest = [1, 2, 3, 4]   # first = 1, rest = [2, 3, 4]
```

#### Dicts: The Workhorse

Python runs on dictionaries; modules, objects and keyword arguments are dicts under the hood. Keys must be immutable (strings, numbers, tuples); lookups are fast no matter how big the dict gets.

```python
ages = {"alex": 31, "sam": 27}
ages["jordan"] = 24
print(ages["sam"], ages.get("priya"), ages.get("priya", 0), "alex" in ages)
# 27 None 0 True
for name, age in ages.items():
    print(f"{name}: {age}")
print(ages | {"priya": 29})   # merge into a new dict
```

`ages["priya"]` would raise `KeyError`; `.get()` returns a default instead. Pick based on whether a missing key is a bug (use `[]` and let it raise) or normal (use `.get`).

Python 3.15 adds a built-in **`frozendict`**: an immutable, hashable dict, handy as a constant or as a key in another dict. `frozendict(x=1, y=2)` can't be changed after creation.

#### Sets

```python
seen = {"192.0.2.1", "192.0.2.2"}
seen.add("192.0.2.1")         # already there: no change
print(len(seen))              # 2
print({"a", "b"} & {"b", "c"}, {"a", "b"} - {"b"})   # {'b'} {'a'}
```

`x in some_list` checks every element, one by one; `x in some_set` is a single hash lookup. If you're testing membership in a loop, convert the list to a set first. Section 21 shows the difference as a curve.

#### Two Helpers From `collections`

```python
from collections import Counter, defaultdict

words = "to be or not to be that is the question".split()
print(Counter(words).most_common(2))   # [('to', 2), ('be', 2)]

groups = defaultdict(list)             # missing keys start as []
for w in words:
    groups[len(w)].append(w)
print(dict(groups))
# {2: ['to', 'be', 'or', 'to', 'be', 'is'], 3: ['not', 'the'], 4: ['that'], 8: ['question']}
```

`Counter` is the whole first version of tallyho (Section 22).

> **Try It Yourself (5 mins):** You have `ips = ["192.0.2.1", "192.0.2.7", "192.0.2.1", "198.51.100.4", "192.0.2.1"]`. In one line each: (a) how many *unique* IPs? (b) which IP appears most, and how often? (c) a dict mapping each IP to its count, sorted by count, highest first.

### 8. Control Flow, Comprehensions and `match`

Python marks blocks with **indentation** (four spaces, by convention and by ruff), not braces. It's the first thing people notice and the first thing they stop noticing.

#### if / elif / else, for and while

```python
for status in [200, 404, 503]:
    if status < 300:
        print(status, "ok")
    elif status < 500:
        print(status, "client error")
    else:
        print(status, "server error")
```

Python's `for` loops over *items*, not indexes. When you do need the index, or two sequences at once, use the built-in helpers instead of `range(len(...))`:

```python
for i, lang in enumerate(["py", "rs"], start=1):
    print(i, lang)            # 1 py / 2 rs
for letter, number in zip("abc", [1, 2, 3]):
    print(letter, number)     # a 1 / b 2 / c 3
```

`break` leaves a loop, `continue` skips to the next item, and `while condition:` loops until the condition is false. (Loops can also have an `else:` that runs only if the loop *didn't* `break`; it's legal and occasionally neat, but surprises readers, so comment it if you use it.)

The **walrus operator** `:=` assigns inside an expression, handy when you'd otherwise compute something twice:

```python
if (count := len(words)) > 5:
    print(f"long sentence ({count} words)")
```

#### Comprehensions: Loops That Build Things

A **comprehension** builds a list, dict or set from a loop in one readable line:

```python
squares = [n * n for n in range(6)]               # [0, 1, 4, 9, 16, 25]
evens = [n for n in range(10) if n % 2 == 0]       # [0, 2, 4, 6, 8]
lengths = {w: len(w) for w in ["py", "rust", "c"]} # {'py': 2, 'rust': 4, 'c': 1}
total = sum(n * n for n in range(1_000_000))       # generator: no list in memory
```

With round brackets you get a **generator expression**, which produces values one at a time instead of building a list (Section 14). Rule of thumb: if a comprehension needs more than one `for` and one `if`, or doesn't fit on a line or two, write a normal loop. Clever is the enemy of readable.

#### `match`: Structural Pattern Matching

Since 3.10, `match` compares a value against *shapes*, pulling out pieces as it goes. It's far more than a `switch`:

```python
def describe(command: str) -> str:
    match command.split():
        case ["quit" | "exit"]:
            return "bye"
        case ["go", direction] if direction in {"north", "south"}:
            return f"walking {direction}"
        case ["go", _]:
            return "can't go that way"
        case ["take", *items]:
            return f"taking {', '.join(items)}"
        case _:
            return "unknown command"
```

```text
'go north'       -> walking north
'go up'          -> can't go that way
'take lamp key'  -> taking lamp, key
'exit'           -> bye
'dance'          -> unknown command
```

It also matches dicts and types, which is perfect for JSON-ish data:

```python
match event:
    case {"type": "click", "x": int(x), "y": int(y)}:
        print(f"click at {x},{y}")
    case {"type": "key", "key": str(k)}:
        print(f"key {k}")
    case _:
        print("other")
```

Use `match` when you're branching on the *structure* of data; for a plain "is it 1, 2 or 3?", `if/elif` is just as clear.

> **Try It Yourself (8 mins):** (a) Write a comprehension that gives the squares of the odd numbers from 1 to 9. (b) Write a `match` that takes an HTTP status `int` and returns `"ok"` for 200–299, `"redirect"` for 300–399, `"client"` for 400–499 and `"server"` for 500–599. (Hint: `case int(n) if 200 <= n < 300:`.)

### 9. Functions: Arguments, Defaults and the Mutable-Default Trap

Functions are how you name an idea and reuse it. Python's argument system is flexible enough to make APIs pleasant, and it hides exactly one famous trap.

#### Defining and Calling

```python
def area(width: float, height: float = 1.0) -> float:
    """Return the area of a rectangle."""
    return width * height

print(area(3, 4), area(3), area(height=2, width=5))   # 12 3.0 10
```

The string right under `def` is the **docstring**: `help(area)` shows it, and editors display it on hover. The `: float` and `-> float` are type hints (Section 15); Python ignores them at run time, tools don't.

#### Positional, Keyword and Keyword-Only

Arguments can be passed by position or by name. A bare `*` in the signature makes everything after it **keyword-only**, which is great for options, because `connect("example.com", 443, 3)` is a mystery and `timeout=3` isn't:

```python
def connect(host, port=443, *, timeout=10.0, verify=True):
    return f"{host}:{port} timeout={timeout} verify={verify}"

connect("example.com", timeout=3)   # 'example.com:443 timeout=3 verify=True'
connect("example.com", 443, 3)
# TypeError: connect() takes from 1 to 2 positional arguments but 3 were given
```

#### `*args` and `**kwargs`

A parameter `*args` collects extra positional arguments into a tuple; `**kwargs` collects extra keyword arguments into a dict. The same symbols *unpack* when calling:

```python
def total(*numbers, **options):
    print(numbers, options)
    return sum(numbers) * options.get("scale", 1)

total(1, 2, 3, scale=10)      # prints (1, 2, 3) {'scale': 10}, returns 60
args, opts = [1, 2], {"scale": 2}
total(*args, **opts)          # same as total(1, 2, scale=2): returns 6
```

You'll mostly *read* these in library code and decorators (Section 14). In your own functions, explicit parameters are kinder to readers and type checkers.

#### The Mutable-Default Trap

Here's the bug every Python programmer writes once:

```python
def add_item(item, basket=[]):
    basket.append(item)
    return basket

print(add_item("apple"))   # ['apple']
print(add_item("pear"))    # ['apple', 'pear']   <- what?!
```

Default values are evaluated **once, when the `def` runs**, not on each call. Every call without `basket` shares that one list, and mutations pile up (Figure 1 again: one object, many names). The fix is the `None` sentinel idiom:

```python
def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket
```

Ruff flags the bad version (rule `B006`), which is one of many reasons to run it (Section 16).

#### Returning Several Values, Closures and Lambdas

Return a tuple and unpack it: `lo, hi = min_max(values)`. Functions are objects too: you can pass them around, store them in dicts, and return them from other functions. An inner function that remembers variables from its enclosing function is a **closure**:

```python
def make_counter():
    count = 0
    def increment():
        nonlocal count      # rebind the outer variable, not a new local one
        count += 1
        return count
    return increment

tick = make_counter()
tick(); tick()
print(tick())               # 3
```

A **lambda** is a tiny unnamed function, fine for a one-line `key=`: `sorted(names, key=lambda s: len(s))` (or just `key=len`). If it needs a name or a second line, use `def`.

#### Scope in One Paragraph

Names are looked up **LEGB**: Local (this function), Enclosing (outer functions), Global (the module), Built-in. Assigning to a name inside a function makes it local unless you declare `global` or `nonlocal`. Needing `global` is usually a sign the value should be a parameter, a return value, or an attribute on an object.

> **Try It Yourself (8 mins):** (a) Write `def clamp(value, low=0, high=100)` that returns `value` limited to the range, and call it with keywords only for the limits. (b) Without running it, predict the output of `def f(x, seen=set()): seen.add(x); return len(seen)` called as `f(1); f(2); print(f(1))`. Then run it and fix the function.

### 10. Modules, Packages and the Import System

Once code outgrows one file, you split it into **modules** (one `.py` file each) and **packages** (a folder of modules). Understanding how `import` finds them explains a whole category of "but it's right there!" errors.

#### Modules and Packages

A module is just a file. `import shapes` runs `shapes.py` top to bottom *once*, caches the resulting module object in `sys.modules`, and binds the name `shapes` to it. Later imports anywhere in the program get the cached copy.

A package is a directory of modules, usually with an `__init__.py` (which runs when the package is first imported and is often empty):

```text
geometry/
├── __init__.py
└── shapes.py
```

```python
import geometry.shapes                    # use as geometry.shapes.area_of_circle(2)
from geometry.shapes import area_of_circle
from geometry import shapes as sh         # alias
```

Prefer importing the module (`from geometry import shapes`) or specific names. Avoid `from x import *`: it dumps unknown names into your namespace and defeats your editor and linter.

#### `if __name__ == "__main__":`

Every module has a `__name__`. When imported, it's the module's dotted name (`"geometry.shapes"`); when the file is run directly, it's `"__main__"`. That gives you one file that works both as a library and as a script:

```python
# shapes.py
import math

def area_of_circle(r: float) -> float:
    return math.pi * r * r

if __name__ == "__main__":
    # runs for `python shapes.py`, NOT for `import shapes`
    print(area_of_circle(1))
```

Without that guard, importing the module would also run the demo code, which is surprising at best and destructive at worst. You can also run a module inside a package with `python -m geometry.shapes`, which sets up the import path correctly; this is how `python -m pip`, `python -m venv` and `python -m pytest` work.

#### How `import` Finds Things

```mermaid
flowchart LR
    A["import requests"] --> B{"In sys.modules?"}
    B -- yes --> Z["Reuse the cached module"]
    B -- no --> C["Search each folder on sys.path, in order"]
    C --> H{"Found?"}
    H -- yes --> I["Run it once, cache it, bind the name"]
    H -- no --> X["ModuleNotFoundError"]
```

`sys.path` (print it to see yours) lists, in order: the script's own folder (or the current directory for `python -m` and the REPL), any `PYTHONPATH` entries, the standard library, and finally the `site-packages` folder of the **running** interpreter, which is where your virtual environment's packages live.

Two consequences you will hit sooner or later:

1. **Packages are found in the site-packages of the Python that's running.** If you installed `requests` into one environment and run another interpreter, you get `ModuleNotFoundError` even though "it's installed." Section 34 is mostly about this.
2. **Your own files can shadow library modules.** Name a script `random.py` or `email.py` and `import random` finds *yours* first. Recent Pythons say so directly:

```text
AttributeError: module 'random' has no attribute 'randint' (consider renaming
'/home/sam/p3/random.py' since it has the same name as the standard library
module named 'random' and prevents importing that standard library module)
```

#### Absolute vs Relative Imports and the `src` Layout

Inside a package, `from . import shapes` (relative) and `from geometry import shapes` (absolute) both work. Absolute imports are clearer and are what tallyho uses. Modern projects put their package under `src/` (`src/tallyho/...`, the layout `uv init` creates). That sounds fussy, but it guarantees your tests import the *installed* package rather than accidentally picking up files from the current directory, so "works on my machine" really means it.

Python 3.15 also adds **explicit lazy imports**: `lazy import json` defers actually loading the module until the name is first used, which can cut start-up time for command-line tools. It's new, and only allowed at module top level; you'll see it in performance-sensitive code (Section 21).

> **Try It Yourself (6 mins):** In an empty folder, create `mathbits.py` with a function `double(x)` and an `if __name__ == "__main__":` block that prints `double(21)`. Run it with `python mathbits.py`, then `import mathbits` in the REPL and check that nothing prints. Finally create a file named `json.py` next to it, run `python -c "import json; print(json.dumps([1]))"`, read the error, and delete `json.py`.

### 11. Errors and Exceptions Done Well

Things go wrong: files vanish, networks drop, users type "twelve." Python reports problems by **raising exceptions**, and good code decides deliberately which ones to handle, where, and what to tell the human.

#### Reading a Traceback (Bottom-Up)

```python
def parse_size(field):
    return int(field)

def total_bytes(lines):
    return sum(parse_size(line.split()[-1]) for line in lines)

print(total_bytes(["GET / 200 512", "GET /x 304 -"]))
```

```text
Traceback (most recent call last):
  File "tb.py", line 7, in <module>
    print(total_bytes(["GET / 200 512", "GET /x 304 -"]))
          ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "tb.py", line 5, in total_bytes
    return sum(parse_size(line.split()[-1]) for line in lines)
  File "tb.py", line 5, in <genexpr>
    return sum(parse_size(line.split()[-1]) for line in lines)
               ~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "tb.py", line 2, in parse_size
    return int(field)
ValueError: invalid literal for int() with base 10: '-'
```

**Read it from the bottom up.** The last line is *what* went wrong (`ValueError`: the string `'-'` isn't a number). The frames above it are *how we got there*, from the outermost call at the top to the line that failed at the bottom. Find the lowest frame in *your* code; that's usually where the fix goes. Here, web logs use `-` for "no bytes," so `parse_size` should handle it.

#### try / except / else / finally

```mermaid
flowchart LR
    T["try: risky code"] -->|"no exception"| E["else: success path"]
    T -->|"exception matches"| X["except: handle it"]
    T -->|"no except matches"| U["propagates to the caller"]
    E --> F["finally: always runs"]
    X --> F
    U --> F
```

```python
import json
from pathlib import Path

def load_settings(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"{path} not found; using defaults")
        return {}
    except json.JSONDecodeError as e:
        raise ValueError(f"{path} is not valid JSON (line {e.lineno})") from e
    else:
        print("parsed OK")
        return data
    finally:
        print("done with", path.name)
```

```text
>>> load_settings(Path("missing.json"))
missing.json not found; using defaults
done with missing.json
{}
```

The rules that separate good exception handling from bad:

1. **Catch specific exceptions.** `except FileNotFoundError:` says exactly what you expected. A bare `except:` or `except Exception:` also swallows your typos (`NameError`), Ctrl+C (bare `except` only), and bugs you'd want to see. If you must catch broadly at the very top of a program, log the full traceback.
2. **Keep the `try` block small.** Wrap only the line that can fail in the way you're handling.
3. **Handle it where you can do something about it.** A low-level function usually can't decide what the user should see; let the exception rise to the layer that can (often `main()`).
4. **Chain with `raise ... from e`.** It keeps the original error as the "direct cause" in the traceback, so you add context without hiding evidence.
5. **Never silently `pass`.** An `except: pass` is a bug you've scheduled for later.

#### Raising Your Own, and Custom Exception Types

Raise the built-in that fits (`ValueError` for a bad value, `TypeError` for a wrong type, `KeyError`, `FileNotFoundError`...) with a message a human can act on:

```python
def mean(values):
    if not values:
        raise ValueError("mean() of an empty list")
    return sum(values) / len(values)
```

For an application or library, define a small hierarchy so callers can catch "anything from this tool" in one go:

```python
class TallyError(Exception):
    """Base class for this program's errors."""

class ConfigError(TallyError):
    """The config file exists but is wrong."""
```

#### EAFP vs LBYL

Python culture prefers **EAFP** ("easier to ask forgiveness than permission"): just try the operation and handle the failure, rather than **LBYL** ("look before you leap") checks. `if path.exists(): path.read_text()` has a race (the file can vanish between the check and the read); `try: path.read_text() except FileNotFoundError:` doesn't.

Python 3.11 added **exception groups** and `except*` for code that can fail in several places at once (concurrent tasks, mostly). You'll meet them with `asyncio.TaskGroup` in Section 20; until then, plain `except` is what you want.

> **Try It Yourself (8 mins):** Fix `parse_size` from the traceback above so `"-"` counts as 0 but anything else non-numeric still raises a `ValueError` whose message includes the bad field. Then call `total_bytes(["GET / 200 512", "GET /x 304 -", "GET /y 200 ten"])` and read the new traceback bottom-up.

### 12. Files, Paths, Encodings, CSV, JSON and TOML

Almost every useful program reads or writes files. The modern toolkit is small: **`pathlib`** for paths, **`with open(...)`** for files, an explicit **encoding**, and the standard-library modules for the common formats.

#### pathlib: Paths as Objects

```python
from pathlib import Path

root = Path("demo")
(root / "logs").mkdir(parents=True, exist_ok=True)   # like mkdir -p
p = root / "logs" / "notes.txt"                      # / joins path parts
p.write_text("first line\nsecond line\n", encoding="utf-8")

print(p.name, p.stem, p.suffix, p.parent, p.exists())
# notes.txt notes .txt demo/logs True
print(p.read_text(encoding="utf-8").splitlines())
# ['first line', 'second line']
print(sorted(x.name for x in root.rglob("*.txt")))   # recursive glob
# ['notes.txt']
```

`Path` works the same on Windows, macOS and Linux (it uses the right separator), and `Path.home()`, `.expanduser()`, `.resolve()`, `.iterdir()`, `.glob()`, `.with_suffix()`, `.unlink()` and `.rename()` cover most of what you used to do with `os.path` and `os` string juggling.

#### Opening Files: Always `with`, Always `encoding`

```python
with p.open("a", encoding="utf-8") as f:   # "r" read, "w" overwrite, "a" append, "x" create-new
    f.write("third line\n")

with p.open(encoding="utf-8") as f:
    for n, line in enumerate(f, start=1):  # streams line by line: fine for huge files
        print(n, line.rstrip())
```

The `with` block (a **context manager**, Section 14) closes the file even if an exception flies out of the middle. Iterating over the file object reads one line at a time, so a 10 GB log doesn't need 10 GB of RAM.

**Always pass `encoding="utf-8"` for text files.** Python 3.15 finally makes UTF-8 the default everywhere, but older versions used the operating system's locale encoding (often not UTF-8 on Windows), and your code will meet older Pythons. For bytes (images, archives, anything not text) open with `"rb"`/`"wb"` and no encoding. If you must read text that might contain invalid bytes (old logs, files from unknown sources), `errors="replace"` swaps bad bytes for `�` instead of crashing; tallyho does this.

#### CSV

```python
import csv

rows = [{"ip": "192.0.2.1", "hits": 12}, {"ip": "198.51.100.4", "hits": 3}]
with open("hits.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["ip", "hits"])
    writer.writeheader()
    writer.writerows(rows)

with open("hits.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row, int(row["hits"]) * 2)
# {'ip': '192.0.2.1', 'hits': '12'} 24
# {'ip': '198.51.100.4', 'hits': '3'} 6
```

Two CSV gotchas: open with `newline=""` (the csv module handles line endings itself), and **every value comes back as a string**, so convert numbers yourself. Never parse CSV with `line.split(",")`; quoted fields containing commas will break it. For serious tabular work, pandas or polars read CSV in one line (Section 30).

#### JSON

```python
import json

text = json.dumps(rows, indent=2)        # Python -> JSON text
back = json.loads(text)                  # JSON text -> Python
print(back == rows)                      # True
print(json.dumps({"ok": True, "n": None}))   # {"ok": true, "n": null}
json.dumps({"s": {1, 2}})
# TypeError: Object of type set is not JSON serializable
```

JSON has objects, arrays, strings, numbers, `true`/`false` and `null`, which map to dict, list, str, int/float, bool and `None`. Sets, dates, tuples and your own classes need converting first (tallyho's `to_dict()` in Section 28 does exactly that). Use `json.load(f)`/`json.dump(obj, f)` for file objects.

#### TOML

**TOML** is the config format of modern Python (it's what `pyproject.toml` is written in). The standard library can read it since 3.11:

```toml
# app.toml
[server]
host = "example.com"
port = 8080
tags = ["web", "prod"]
```

```python
import tomllib

with open("app.toml", "rb") as f:        # tomllib wants a BINARY file
    cfg = tomllib.load(f)
print(cfg["server"]["port"] + 1)         # 8081: real ints, not strings
```

`tomllib` only reads; to write TOML, use the third-party `tomli-w` package. Which format when? **JSON** for data exchanged between programs, **TOML** for config files humans edit, **CSV** for tables headed to a spreadsheet.

> [!TIP]
> **Atomic writes.** When overwriting an important file, write to `name.tmp` first, then `Path("name.tmp").replace("name")`. The replace is atomic on the same filesystem, so a crash never leaves a half-written file behind.

> **Try It Yourself (8 mins):** Write a script that creates `scores.csv` with columns `name,score` and three made-up rows, reads it back with `csv.DictReader`, computes the average score, and writes `{"average": ..., "count": 3}` to `summary.json` with `indent=2`. Use `Path` for every file name and `encoding="utf-8"` on every text open.

### 13. Classes, Dataclasses and When Not to Bother

Classes bundle data with the functions that work on it. Python supports them fully, but it doesn't force you to use them, and a lot of good Python is plain functions and dicts. Learn both, then choose.

#### A Plain Class

```python
class BankAccount:
    """A toy account. Not for real money."""
    interest_rate = 0.02          # class attribute: shared by all accounts

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner        # instance attributes: one set per object
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount

    def __repr__(self) -> str:
        return f"BankAccount({self.owner!r}, {self.balance!r})"

acct = BankAccount("Sam")
acct.deposit(50)
print(acct, acct.balance)    # BankAccount('Sam', 50.0) 50.0
```

`__init__` sets up a new object; `self` is the object itself, passed automatically. Methods with double underscores ("dunder" methods) hook into Python's syntax: `__repr__` controls how the object prints, `__eq__` defines `==`, `__len__` makes `len()` work, `__iter__` makes `for` work. There's no `private` keyword; a leading underscore (`self._cache`) is the convention for "internal, don't touch."

#### Dataclasses: Classes for Data, Without the Boilerplate

Most classes you write mainly hold data. The `@dataclass` decorator writes `__init__`, `__repr__` and `__eq__` for you from type-annotated fields:

```python
from dataclasses import dataclass, field

@dataclass
class Point:
    x: float
    y: float

    def distance_to(self, other: "Point") -> float:
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

p, q = Point(0, 0), Point(3, 4)
print(q, p.distance_to(q), Point(3, 4) == q)   # Point(x=3, y=4) 5.0 True

@dataclass(frozen=True, slots=True)
class Request:
    path: str
    status: int
    tags: list[str] = field(default_factory=list)   # NOT tags: list = []

r = Request("/login", 401)
r.status = 200   # FrozenInstanceError: cannot assign to field 'status'
```

`frozen=True` makes instances immutable (and hashable, so they can go in sets), and `slots=True` makes them smaller and faster. `field(default_factory=list)` is the dataclass version of the mutable-default fix from Section 9. tallyho's `LogRecord` is exactly this kind of frozen dataclass.

#### Properties, Inheritance and `super()`

A `@property` makes a computed value look like an attribute:

```python
class Temperature:
    def __init__(self, celsius: float) -> None:
        self.celsius = celsius

    @property
    def fahrenheit(self) -> float:
        return self.celsius * 9 / 5 + 32

print(Temperature(100).fahrenheit)   # 212.0
```

Inheritance lets a subclass reuse and override a parent's methods, and `super()` calls the parent's version:

```python
class Dog:
    def speak(self) -> str:
        return "Woof"

class Puppy(Dog):
    def speak(self) -> str:
        return super().speak() + " (tiny)"   # 'Woof (tiny)'
```

Use inheritance sparingly. Deep class trees are hard to follow; **composition** (an object that *has* a helper, rather than *is* a subtype of one) is usually clearer.

#### Protocols in a Line

Python is **duck-typed**: if it has a `.write()` method, you can write to it, whatever its class. A `typing.Protocol` lets a type checker understand that: `class Writer(Protocol): def write(self, text: str, /) -> int: ...` accepts `sys.stdout`, an open file and an `io.StringIO`, none of which inherit from anything you wrote.

#### When Not to Use a Class

- If it has **one method besides `__init__`**, it's a function wearing a costume. Write the function.
- If it's **only data**, a dataclass (or a plain dict, for loose JSON-like data) is enough.
- If you're writing `Manager`, `Helper` or `Util` classes with only static methods, that's a module. Python modules are already namespaces.
- Reach for a class when you have **state plus behavior that must stay consistent** (an account that can't go negative, a cache with a connection to close) or when a library expects one.

> **Try It Yourself (8 mins):** Write a frozen dataclass `Money` with fields `amount: int` (in cents) and `currency: str`, plus a method `add(self, other)` that returns a new `Money` and raises `ValueError` if the currencies differ. Check that `Money(250, "USD").add(Money(199, "USD"))` equals `Money(449, "USD")` and that `{Money(1, "USD"), Money(1, "USD")}` has length 1.

### 14. Iterators, Generators, Context Managers and Decorators

These four features are what make idiomatic Python *feel* like Python: loops that stream gigabytes in constant memory, cleanup that can't be forgotten, and behavior you can bolt onto any function with one line.

#### Iterators: What `for` Really Does

`for x in thing` calls `iter(thing)` to get an **iterator**, then calls `next()` on it until it raises `StopIteration`:

```python
it = iter([10, 20, 30])
print(next(it), next(it), next(it))   # 10 20 30
next(it)                              # StopIteration: used up
```

Lists, dicts, strings, files, `range`, `zip` and `enumerate` are all iterable. Some iterators are one-shot (files, generators, `zip`): loop over them twice and the second loop sees nothing.

#### Generators: Functions That Pause

A function containing `yield` is a **generator**. Calling it doesn't run the body; it returns a generator object that runs up to each `yield`, hands out a value, and pauses until asked for the next:

```python
def countdown(n):
    print("starting")
    while n > 0:
        yield n
        n -= 1
    print("liftoff")

for x in countdown(3):
    print(x)
# starting / 3 / 2 / 1 / liftoff
```

The payoff is **pipelines that stream**. Each stage pulls one item at a time from the previous one, so memory stays flat however big the input is:

```python
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")

def only_errors(lines):
    return (line for line in lines if line.startswith("ERROR"))

for line in only_errors(read_lines("demo.log")):
    print(line)
# ERROR disk full
# ERROR timeout
```

tallyho's `iter_records()` is this pattern. The `itertools` module (Section 18) is a whole toolbox of iterator building blocks.

#### Context Managers: Setup and Guaranteed Cleanup

A `with` block runs setup code on entry and cleanup code on exit, *however* it exits (normally, `return`, or exception). Files, locks, database transactions and network connections all use it. You can write your own in two ways: a class with `__enter__`/`__exit__` (tallyho's `Cache` in Section 27 does this), or a generator with `@contextmanager`:

```python
import time
from contextlib import contextmanager

@contextmanager
def timer(label):
    start = time.perf_counter()
    try:
        yield                  # the body of the with-block runs here
    finally:
        print(f"{label}: {time.perf_counter() - start:.3f} s")

with timer("sum"):
    total = sum(range(10_000_000))
# sum: 0.045 s
```

#### Decorators: Wrapping Functions

A **decorator** is a function that takes a function and returns a replacement, usually a wrapper that adds behavior. `@decorator` above a `def` is shorthand for `func = decorator(func)`:

```python
import functools

def log_calls(func):
    @functools.wraps(func)            # keep the original name and docstring
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result!r}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

add(2, 3)
# calling add(2, 3)
# add returned 5
```

You'll *use* decorators far more than you write them: `@dataclass`, `@property`, `@staticmethod`, `@pytest.fixture`, web-framework routes like `@app.get("/")`, and caching:

```python
@functools.cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(90))            # 2880067194370816120, instantly
print(fib.cache_info())   # CacheInfo(hits=88, misses=91, maxsize=None, currsize=91)
```

Without the cache, `fib(90)` would take longer than you'll live; with it, each value is computed once.

> **Try It Yourself (10 mins):** (a) Write a generator `chunks(items, size)` that yields lists of `size` items (the last one may be shorter), so `list(chunks([1, 2, 3, 4, 5], 2))` is `[[1, 2], [3, 4], [5]]`. (b) Write a decorator `retry(times)` that re-calls a function up to `times` times if it raises, and re-raises the last error. (Hint: a decorator *with arguments* is a function that returns a decorator.)

## Part 3: The Professional Toolbelt

### 15. Type Hints and a Type Checker

Python never *requires* types, which is great for a ten-line script and painful in a ten-thousand-line codebase where nobody remembers what `data` holds. **Type hints** are optional annotations that say what a function expects and returns. Python itself ignores them at run time; a separate **type checker** reads them and reports mistakes before you run anything. Think of it as a spell-checker for data flow.

#### The Syntax You Actually Need

```python
def greet(name: str, times: int = 1) -> str: ...
ports: list[int] = [80, 443]
ages: dict[str, int] = {}
pair: tuple[str, int] = ("sam", 27)
maybe: str | None = None                 # "a str, or None"
from collections.abc import Iterable, Iterator, Callable
def total(xs: Iterable[float]) -> float: ...
def apply(f: Callable[[int], int], x: int) -> int: ...
type Matrix = list[list[float]]          # a type alias (3.12+)
```

Since 3.9 you use the built-in `list[int]` and `dict[str, int]` directly, and since 3.10 `X | None` replaces the old `Optional[X]`. For arguments, accept the loosest type that works (`Iterable` rather than `list`); for return values, promise the specific one.

#### What a Checker Catches

Here's a bug that runs fine in testing and crashes in production:

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    email: str | None = None

def find_user(users: list[User], name: str) -> User | None:
    for u in users:
        if u.name == name:
            return u
    return None

def email_domain(users: list[User], name: str) -> str:
    user = find_user(users, name)
    return user.email.split("@")[1]   # two ways to be None!
```

Run it with a missing user and you get `AttributeError: 'NoneType' object has no attribute 'email'`. A type checker spots both problems without running anything:

```text
$ uvx ty check typed.py
error[missing-union-attribute]: Attribute `email` is not defined on `None` in union `User | None`
  --> typed.py:19:12
   |
19 |     return user.email.split("@")[1]
   |            ^^^^^^^^^^
error[missing-union-attribute]: Attribute `split` is not defined on `None` in union `str | None`
Found 2 diagnostics
```

The fix is to handle the `None` cases explicitly (`if user is None or user.email is None: raise LookupError(...)`). After that check, the checker **narrows** the type to `User` and `str`, and the errors disappear. That narrowing (understanding `if x is None: return`, `isinstance`, and `match`) is why typed Python feels so much safer.

#### Choosing a Checker (December 2026)

| Checker | From | Notes |
| :--- | :--- | :--- |
| **mypy** | The Python community (original type checker) | The reference implementation; mature, huge plugin ecosystem; 2.x series |
| **Pyright** | Microsoft | Fast; powers Pylance in VS Code, so you may already be running it |
| **ty** | Astral (makers of uv and ruff) | Written in Rust and very fast; reached its first stable release, 1.0, on December 1, 2026 |

All three understand the same standard type system, so the hints you write are portable. **The Pro Enough recommendation:** use whatever your editor shows you while typing (Pylance, or the ty language server), and run *one* checker in your test command and CI. tallyho uses **mypy in strict mode** because it's the long-standing reference, and its configuration is two lines in `pyproject.toml`:

```toml
[tool.mypy]
strict = true
```

```bash
uv add --dev mypy
uv run mypy src tests
```

#### Typing Habits

- **Annotate function signatures; let the checker infer local variables.** `x = 5` doesn't need `: int`.
- **Start loose and tighten.** On an existing codebase, run the checker without `strict`, fix what it finds, then turn on more strictness module by module.
- **`Any` is an escape hatch, not a type.** It turns checking off for that value. `object` means "truly anything, and I'll check before using it."
- **`# type: ignore[code]`** silences one line; always include the error code and preferably a comment saying why.
- **Third-party libraries** either ship their own types or have stub packages (`types-requests`), which tallyho adds as a dev dependency.

> **Try It Yourself (8 mins):** Copy the `User` example into `typed.py`, run `uvx ty check typed.py` (or `uvx mypy typed.py`), then fix `email_domain` so the checker is happy *and* the function raises a clear `LookupError` for a missing user or email. Bonus: annotate `def mean(values)` from Section 11 so that `mean(["a"])` is flagged.

### 16. Ruff: One Tool for Lint and Format

A **linter** reads your code and flags likely bugs and bad habits; a **formatter** rewrites your code's layout so nobody ever argues about spaces again. The Python world used to need half a dozen tools for this (flake8 and its plugins, isort, pyupgrade, Black...). **Ruff**, from Astral, does all of it, in Rust, fast enough to run on every save.

#### Lint: Catching Bugs You Didn't Know You Wrote

Here's a small, plausible file:

```python
import os, sys
import json

def add_item(item, basket=[]):
    basket.append(item)
    return basket

def check(x):
    if x == None:
        return False
    try:
        return int(x) > 0
    except:
        return False
print( add_item( 'apple' ) )
```

```text
$ uvx ruff check messy.py --select E,F,W,I,B,UP,SIM --output-format concise
messy.py:1:1: E401 [*] Multiple imports on one line
messy.py:1:1: I001 [*] Import block is un-sorted or un-formatted
messy.py:1:8: F401 [*] `os` imported but unused
messy.py:1:12: F401 [*] `sys` imported but unused
messy.py:2:8: F401 [*] `json` imported but unused
messy.py:4:27: B006 Do not use mutable data structures for argument defaults
messy.py:9:13: E711 Comparison to `None` should be `cond is None`
messy.py:13:5: E722 Do not use bare `except`
Found 8 errors.
[*] 5 fixable with `--fix` (2 unsafe fixes available with `--fix --unsafe-fixes`).
```

Every code links to an explanation (`ruff rule B006` prints it). The `[*]` ones are safe to auto-fix with `ruff check --fix`; the "unsafe" fixes might change behavior, so ruff makes you ask for them. The others (the mutable default from Section 9, the bare `except` from Section 11) need a human.

Rule codes come in families, named after the older tools they replace: `E`/`W` (pycodestyle style), `F` (Pyflakes: unused imports, undefined names), `I` (isort: import order), `B` (flake8-bugbear: likely bugs), `UP` (pyupgrade: modern syntax for your Python version), `SIM` (simplifications), `RUF` (ruff's own). Ruff's default rule set has grown over the years (recent versions already include import sorting and the most important bugbear checks), so rather than depend on whatever the current default is, name the families you want in `pyproject.toml`. tallyho's:

```toml
[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "W", "I", "B", "UP", "SIM", "RUF"]
```

#### Format: Stop Thinking About Layout

```bash
uvx ruff format .           # rewrite files in place
uvx ruff format --check .   # CI mode: fail if anything would change
```

`ruff format` produces Black-compatible output: double quotes, consistent spacing, trailing commas, long lines wrapped. You'll disagree with it occasionally. That's fine; the point is that *everyone's* code looks the same, so diffs only show real changes. For a block you genuinely want hand-aligned (a table of numbers, say), `# fmt: skip` or `# fmt: off` / `# fmt: on` exempt it; tallyho's fast timestamp parser uses one.

#### Wiring It In

- **Editor:** install the Ruff extension for VS Code (or enable ruff in PyCharm) and turn on format-on-save plus "fix all" on save.
- **Project:** `uv add --dev ruff`, then `uv run ruff check .` and `uv run ruff format .`.
- **Before every commit:** a `pre-commit` hook or just a habit; **in CI:** `ruff check` and `ruff format --check` (Section 33).

> **Try It Yourself (5 mins):** Save the messy file above as `messy.py` and run `uvx ruff check messy.py --select E,F,W,I,B,UP,SIM`, then `uvx ruff check --fix` and `uvx ruff format messy.py`. Which two problems are still left, and how do you fix each by hand? Run `uvx ruff rule E722` to read the explanation of one.

### 17. Testing with pytest

A test is a small program that checks your real program does what you think. Tests are how you change code next month without fear, and **pytest** is the tool nearly every Python project uses: write plain functions named `test_*` with plain `assert` statements, and pytest finds and runs them.

#### Your First Tests

Say you have a function that turns titles into URL-friendly "slugs":

```python
# slugify.py
import re

def slugify(title: str, max_len: int = 40) -> str:
    """Turn 'Hello, World!' into 'hello-world' for URLs and file names."""
    words = re.findall(r"[a-z0-9]+", title.lower())
    slug = "-".join(words)
    return slug[:max_len]
```

```python
# test_slugify.py
import pytest
from slugify import slugify

def test_basic():
    assert slugify("Hello, World!") == "hello-world"

@pytest.mark.parametrize(
    ("title", "expected"),
    [
        ("Python 3.15 Is Out", "python-3-15-is-out"),
        ("  lots   of   space ", "lots-of-space"),
        ("", ""),
        ("Ünïcödé Tïtle", "unicode-title"),
    ],
)
def test_examples(title, expected):
    assert slugify(title) == expected

def test_max_len_does_not_end_with_dash():
    assert not slugify("a" * 39 + " bcd").endswith("-")
```

`@pytest.mark.parametrize` runs one test function once per row, so adding a case is one line. Run it:

```text
$ uv run --with pytest pytest -q
....FF.                                                                  [100%]
...
>       assert slugify(title) == expected
E       AssertionError: assert 'n-c-d-t-tle' == 'unicode-title'
E         - unicode-title
E         + n-c-d-t-tle
...
E       AssertionError: assert not True
E        +    where 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa-' = slugify((('a' * 39) + ' bcd'))
=========================== short test summary info ============================
FAILED test_slugify.py::test_examples[\xdcn\xefc\xf6d\xe9 T\xeftle-unicode-title]
FAILED test_slugify.py::test_max_len_does_not_end_with_dash - AssertionError:...
2 failed, 5 passed in 0.01s
```

Two real bugs, found by writing down what we *expected*. Notice how pytest rewrites a plain `assert` to show both sides of the comparison; that's its signature feature. The fix normalizes accented letters to ASCII and trims a trailing dash:

```python
import re
import unicodedata

def slugify(title: str, max_len: int = 40) -> str:
    ascii_title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    words = re.findall(r"[a-z0-9]+", ascii_title.lower())
    return "-".join(words)[:max_len].rstrip("-")
```

```text
7 passed in 0.04s
```

#### Fixtures: Reusable Setup

A **fixture** is a function that prepares something a test needs; a test asks for it by naming it as a parameter. pytest ships useful ones: `tmp_path` (a fresh temporary directory), `monkeypatch` (temporarily change environment variables, attributes or the working directory), `capsys` (capture printed output) and `caplog` (capture log messages). Your own fixtures go in `conftest.py`, where every test file can use them:

```python
@pytest.fixture
def titles_file(tmp_path):
    p = tmp_path / "titles.txt"
    p.write_text("First Post\nSecond Post\n", encoding="utf-8")
    return p

def test_slugify_file(titles_file):
    lines = titles_file.read_text(encoding="utf-8").splitlines()
    assert [slugify(t) for t in lines] == ["first-post", "second-post"]
```

To test that something raises, use `pytest.raises` as a context manager, optionally matching the message: `with pytest.raises(ValueError, match="empty"): mean([])`.

#### Coverage: What Didn't You Test?

```bash
uv add --dev pytest pytest-cov
uv run pytest --cov=slugify --cov-report=term-missing
```

```text
Name         Stmts   Miss  Cover   Missing
------------------------------------------
slugify.py       7      0   100%
```

Coverage tells you which lines never ran during tests; the `Missing` column lists them. Treat it as a flashlight, not a score. 100% coverage doesn't mean correct (you can execute a line without checking its result), but 40% means large parts of your code have never been run by anyone on purpose.

#### What to Test

- **The happy path, the edges and the errors:** a normal input, an empty one, a huge one, a malformed one.
- **Bugs, once each:** when you fix a bug, first write a test that fails because of it. It can never come back silently.
- **Behavior, not implementation:** test what a function returns or does, not which private helpers it calls, so you can refactor freely.
- **Keep tests fast and independent:** no shared state, no real network (Section 24 shows how tallyho tests HTTP with a throwaway local server).

> **Try It Yourself (10 mins):** Write tests for `clamp(value, low=0, high=100)` from Section 9 using one `parametrize` with at least five cases (below, inside, above, exactly at each limit), plus a test that `clamp(5, low=10, high=0)` raises `ValueError`. Make the last test fail first, then add the check to `clamp`.

### 18. A Tour of the Standard Library

Python's motto is "batteries included": a fresh install can parse arguments, log, run programs, do time zones, talk SQL and match regular expressions without installing anything. Knowing what's in the box saves you from adding dependencies (and supply-chain risk, Section 32) for problems that are already solved.

#### argparse: Command-Line Interfaces

```python
import argparse

p = argparse.ArgumentParser(prog="greet", description="Say hello.")
p.add_argument("name")                                    # positional
p.add_argument("-n", "--times", type=int, default=1)      # option with a value
p.add_argument("--shout", action="store_true")            # on/off flag
args = p.parse_args()
```

```text
$ python greet.py Priya -n 2 --shout
Namespace(name='Priya', times=2, shout=True)
```

You get `--help`, type conversion and error messages for free. tallyho's whole CLI is argparse (Section 23). Popular third-party alternatives (Click, Typer) are nicer for big CLIs, but argparse is always there.

#### logging: print() for Grown-Ups

```python
import logging

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
                    datefmt="%H:%M:%S")
log = logging.getLogger("backup")
log.debug("not shown at INFO level")
log.info("copied %d files", 42)
log.warning("disk %s is %d%% full", "/data", 91)
```

```text
23:13:35 INFO backup: copied 42 files
23:13:35 WARNING backup: disk /data is 91% full
```

Levels (`DEBUG` < `INFO` < `WARNING` < `ERROR` < `CRITICAL`) let you turn detail up and down without editing code; logs go to stderr by default so they don't pollute real output. Libraries create loggers with `logging.getLogger(__name__)` and *never* call `basicConfig`; the application configures logging once, in `main()`. Pass values as arguments (`"copied %d files", n`) rather than f-strings, so the formatting is skipped when the level is off.

#### subprocess: Running Other Programs

```python
import subprocess

result = subprocess.run(["git", "--version"], capture_output=True, text=True, check=True)
print(result.stdout.strip())          # git version 2.54.0 ...
```

Pass the command as a **list**, not a string, and leave `shell=False` (the default). That way an argument like `"my file; rm -rf ~"` is just a weird file name, not a second command (Section 32). `check=True` raises `CalledProcessError` on a non-zero exit, carrying `.returncode` and `.stderr`.

#### datetime and zoneinfo: Time Without Tears

```python
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

launch = datetime(2026, 12, 8, 14, 30, tzinfo=ZoneInfo("America/New_York"))
print(launch.isoformat())                        # 2026-12-08T14:30:00-05:00
print(launch.astimezone(ZoneInfo("Asia/Tokyo")).strftime("%Y-%m-%d %H:%M %Z"))
# 2026-12-09 04:30 JST
print(launch.astimezone(timezone.utc) + timedelta(days=1, hours=2))
# 2026-12-09 21:30:00+00:00
```

The rule: **store and compute in UTC with time-zone-aware datetimes; convert to local time only to display.** A datetime without `tzinfo` ("naive") has no idea where it is, and mixing naive and aware values raises `TypeError`, which is a favor. `zoneinfo` uses the system's time-zone database (on Windows, `uv add tzdata` supplies it). Use ISO 8601 strings (`.isoformat()`, `datetime.fromisoformat()`) when writing times to files.

#### itertools, collections, functools: Power Tools

```python
import itertools
list(itertools.batched(range(7), 3))      # [(0, 1, 2), (3, 4, 5), (6,)]   (3.12+)
list(itertools.pairwise([1, 4, 9, 16]))   # [(1, 4), (4, 9), (9, 16)]
list(itertools.product("ab", [1, 2]))     # [('a', 1), ('a', 2), ('b', 1), ('b', 2)]

from collections import deque
recent = deque(maxlen=3)                  # keeps only the last 3 items
for n in range(6):
    recent.append(n)
print(recent)                             # deque([3, 4, 5], maxlen=3)
```

`collections` also has `Counter` and `defaultdict` (Section 7) and `namedtuple` (a lightweight, immutable record; dataclasses have mostly replaced it). `functools` has `cache`/`lru_cache` (Section 14), `partial` (pre-fill some arguments of a function), `reduce` and `wraps`. `operator.itemgetter(1)` is a faster, clearer `lambda r: r[1]` for sort keys.

#### sqlite3: A Real Database in One File

```python
import sqlite3

con = sqlite3.connect("hits.db")              # or ":memory:" for a throwaway
con.execute("CREATE TABLE IF NOT EXISTS hits (ip TEXT, n INTEGER)")
with con:                                     # a transaction: commit, or roll back on error
    con.executemany("INSERT INTO hits VALUES (?, ?)",
                    [("192.0.2.1", 12), ("198.51.100.4", 3)])
for row in con.execute("SELECT ip, n FROM hits ORDER BY n DESC"):
    print(row)                                # ('192.0.2.1', 12) / ('198.51.100.4', 3)
con.close()
```

SQLite is a full SQL database in a single file, with no server to run, and it's built into Python. It's perfect for caches, local tools and prototypes (tallyho's cache in Section 27). **Always use `?` placeholders** for values, never f-strings: `con.execute("... WHERE ip = ?", (user_input,))` treats even `x'; DROP TABLE hits; --` as plain data. *The "Pro Enough" Guide to Creating & Managing Databases* covers SQL itself.

#### re: Regular Expressions

```python
import re

pat = re.compile(r"(?P<user>[\w.]+)@(?P<domain>[\w.-]+\.[a-z]{2,})")
m = pat.search("contact: alex.r@example.com today")
print(m["user"], m["domain"])                       # alex.r example.com
print(re.findall(r"\b\d{3}\b", "codes 200, 404 and 5000"))   # ['200', '404']
print(re.sub(r"\s+", " ", "too    many\n spaces"))           # too many spaces
```

Use raw strings for patterns, named groups (`(?P<name>...)`) for readability, and `re.compile` for patterns used in a loop. `search` finds a match anywhere; `match` only at the start (3.15 adds `re.prefixmatch()` as a clearer name for that); `fullmatch` requires the whole string. Regexes are powerful and easy to overuse: if `str.split` or `startswith` does the job, prefer it. tallyho parses each log line with one compiled regex.

#### Other Batteries Worth Knowing

`shutil` (copy and move trees, `shutil.which("git")`), `tempfile` (safe temporary files), `hashlib` (SHA-256 and friends), `secrets` (cryptographically secure tokens), `statistics` (mean, median, stdev), `textwrap`, `difflib`, `uuid`, `http.server` (an instant local web server: `python -m http.server`), `unittest.mock` (fake objects in tests), and `pprint` for printing nested data readably.

> **Try It Yourself (10 mins):** Write `when.py` that uses argparse to take a time like `2026-12-31T23:00` and a `--tz` option (default `UTC`), treats the input as being in that zone, and prints the same instant in UTC, `Europe/London` and `Asia/Kolkata`. Log (at INFO) which zone you parsed it as, and let `-v` switch the level to DEBUG.

### 19. Talking HTTP: requests and httpx

Sooner or later your program needs to call a web API, download a file or check a URL. The standard library can (`urllib.request`), but almost everyone uses a friendlier third-party client.

#### requests: The Classic

**requests** has been the default HTTP library for over a decade, and its API is the one other libraries copy:

```python
import requests

resp = requests.get(
    "https://api.github.com/repos/python/cpython",
    headers={"Accept": "application/vnd.github+json", "User-Agent": "pro-enough-demo"},
    timeout=10,
)
resp.raise_for_status()          # turn 4xx/5xx into an exception
data = resp.json()               # parse the JSON body into dicts and lists
print(resp.status_code, data["full_name"], data["default_branch"], data["language"])
```

```text
200 python/cpython main Python
```

And when something's wrong:

```python
r = requests.get("https://api.github.com/repos/python/no-such-repo", timeout=10)
print(r.status_code, r.ok)       # 404 False
r.raise_for_status()
# requests.exceptions.HTTPError: 404 Client Error: Not Found for url: ...
```

The habits that matter more than the library:

- **Always set a `timeout`.** Without one, a stuck server can hang your program forever. requests has no default timeout.
- **Check the status.** A 404 or 500 is still a "successful" HTTP exchange; `raise_for_status()` (or checking `r.ok`) makes failure loud.
- **Catch `requests.RequestException`** (the base of connection errors, timeouts and HTTP errors) at the layer that can tell the user something useful. tallyho turns it into its own `FetchError`.
- **Send a descriptive `User-Agent`** and respect rate limits. Many APIs (GitHub's included) reject or throttle anonymous, nameless clients.
- **Use a `requests.Session()`** when making many calls to the same host; it reuses connections and carries headers and cookies.
- **Keep secrets out of URLs and source code.** API tokens go in an environment variable and a header (Section 32).

#### httpx: The Modern Alternative

**httpx** offers a requests-like API plus things requests doesn't do: **async** support and HTTP/2. If you're writing `asyncio` code (next section), it's the natural choice:

```python
import asyncio
import httpx

async def main() -> None:
    async with httpx.AsyncClient(timeout=10) as client:
        responses = await asyncio.gather(*(client.get(u) for u in urls))
    for r in responses:
        print(r.status_code, len(r.content))

asyncio.run(main())
```

One difference that bites people switching from requests: httpx does **not** follow redirects unless you ask (`follow_redirects=True`). httpx is still on 0.x version numbers (0.29 at the time of writing), so pin a version range in your dependencies.

**Which one?** requests for simple synchronous scripts and tools (tallyho uses it); httpx when you need async or HTTP/2. Both are fine; consistency within a project matters more.

> **Try It Yourself (8 mins):** Write `status.py` that takes URLs on the command line and prints each one's status code and response time (`r.elapsed.total_seconds()`), using a 5-second timeout. Make it print `ERROR` with the exception's class name instead of crashing when a host doesn't exist (try `https://no-such-host.example`).

### 20. Concurrency, Honestly: Threads, Processes, asyncio and the GIL

"Make it do several things at once" covers two very different problems, and choosing the wrong tool for yours is the most common concurrency mistake in Python.

- **I/O-bound:** the program spends its time *waiting* (for the network, a disk, a database). Doing ten downloads at once can be ten times faster, because the waiting overlaps.
- **CPU-bound:** the program spends its time *computing* (parsing, number crunching, image processing). Only more CPU cores help.

#### The GIL in One Paragraph

The standard CPython interpreter has a **Global Interpreter Lock (GIL)**: only one thread executes Python bytecode at a time. Threads still help with I/O (a thread waiting on the network releases the GIL), but CPU-heavy Python code in threads takes turns on one core. The workarounds were always **processes** (each with its own interpreter and GIL) or C extensions like NumPy that release the GIL while they compute. Since 3.13 there's a **free-threaded build** without the GIL; Python 3.14 made it officially supported, and 3.15 gave extensions a stable ABI for it. It's still a separate, optional build (`python3.15t`), single-threaded code runs a little slower on it, and some C extensions aren't ready yet.

#### I/O-Bound: Threads or asyncio

```python
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

def fake_download(n: int) -> int:
    time.sleep(0.5)            # stands in for waiting on the network
    return n * 100

async def fake_download_async(n: int) -> int:
    await asyncio.sleep(0.5)   # awaits instead of blocking
    return n * 100

async def main_async() -> list[int]:
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(fake_download_async(n)) for n in range(10)]
    return [t.result() for t in tasks]

with ThreadPoolExecutor(max_workers=10) as pool:
    results = list(pool.map(fake_download, range(10)))
results = asyncio.run(main_async())
```

```text
[0, 100, 200] sequential 5.04 s
[0, 100, 200] threads    0.51 s
[0, 100, 200] asyncio    0.50 s
```

Ten half-second waits take five seconds in a row and half a second overlapped, either way.

- **Threads** (`concurrent.futures.ThreadPoolExecutor`) work with ordinary blocking code like requests. Easiest to add to an existing program. Shared data needs care: use a `queue.Queue` or a `threading.Lock`, or better, have each task return its result and collect them, as above.
- **asyncio** runs thousands of tasks on one thread. Functions are `async def`, and every place that waits says `await`. It scales further and makes cancellation and timeouts tidy (`asyncio.timeout(5)`), but it's "all or nothing": a blocking call such as `time.sleep` or `requests.get` inside an async function freezes *every* task. You need async libraries (httpx, asyncpg...). `asyncio.TaskGroup` (3.11+) runs a group of tasks and, if one fails, cancels the rest and raises an `ExceptionGroup` (Section 11).

#### CPU-Bound: Processes (or the Free-Threaded Build)

`code/bench_concurrency.py` counts primes four times over, deliberately slowly, in pure Python. Here it is on both builds of CPython 3.15.2 on an 18-core Mac:

![Grouped bar chart: on the standard build, sequential 2.33 s, 4 threads 2.33 s, 4 processes 0.79 s; on the free-threaded build, sequential 2.80 s, 4 threads 0.76 s, 4 processes 0.91 s.](figures/fig04_concurrency.svg)

*Figure 2. A CPU-bound job: threads don't help with the GIL on; on the free-threaded build they do. Processes help on both, paying some start-up cost.*

The story in three bars: with the GIL, threads are no faster than doing the work in a row; processes (`ProcessPoolExecutor`, same interface) give a real speedup at the cost of start-up time and copying data between processes. On the free-threaded build, threads finally scale across cores, while single-threaded code is about 20% slower in this test. That's why the free-threaded build is opt-in for now.

```mermaid
flowchart TD
    Q{"What is the program waiting on?"} -->|"network, disk, database"| IO{"Already async code or need 1000s of tasks?"}
    IO -->|yes| A["asyncio + async libraries (httpx)"]
    IO -->|no| T["ThreadPoolExecutor"]
    Q -->|"the CPU (computing)"| V{"Can NumPy, polars or a C/Rust library do it?"}
    V -->|yes| N["Vectorize: usually the biggest win"]
    V -->|no| P["ProcessPoolExecutor, or threads on the free-threaded build"]
```

> [!TIP]
> **Before going parallel, make it faster in one thread.** A better algorithm or a NumPy call (next section) often beats eight cores of slow code, and has no race conditions.

> **Try It Yourself (10 mins):** Run `code/bench_concurrency.py` from this guide's repo on your machine with `uv run --no-project -p 3.15 python code/bench_concurrency.py`, then with `-p 3.15t`. Which configuration wins on your machine, and what's your speedup for "4 processes" over "sequential" on the standard build?

### 21. Performance: Measure First

"Python is slow" is true for tight loops of pure Python arithmetic and irrelevant for most programs, which wait on disks and networks. The professional approach is the same in every language: **measure, find the one hot spot, fix that, measure again.** Guessing where time goes is wrong more often than not.

#### Big-O in a Paragraph

Before any profiler, think about how work grows with input size *n*. A dict or set lookup is O(1) (constant, whatever the size), scanning a list is O(n), sorting is O(n log n), and a loop inside a loop over the same data is O(n²). Figure 3 shows why the last one hurts: at a million items, O(n²) is a trillion steps.

![Line chart of steps against input size for O(1), O(log n), O(n), O(n log n) and O(n squared); the n-squared curve shoots off the top of the chart by n = 20.](figures/fig02_bigo.svg)

*Figure 3. How the common complexities grow. The algorithm usually matters more than the language.*

#### timeit: Small Comparisons

```text
$ python -m timeit -s "items = list(range(100_000)); target = 99_999" "target in items"
1000 loops, best of 5: 321 usec per loop
$ python -m timeit -s "items = set(range(100_000)); target = 99_999" "target in items"
20000000 loops, best of 5: 9.86 nsec per loop
```

Same question, 30,000 times faster, by picking the right container (Section 7).

#### cProfile: Where Does the Time Go?

`cProfile` (in the standard library) counts every function call and how long it took. Here's a de-duplicator that keeps seen items in a list:

```python
def dedupe(items):
    seen = []
    out = []
    for x in items:
        if x not in seen:      # O(n) scan inside an O(n) loop
            seen.append(x)
            out.append(x)
    return out
```

```text
$ python -m cProfile -s cumtime slowdedupe.py
         260568 function calls (260537 primitive calls) in 1.185 seconds
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    1.160    1.160    1.161    1.161 slowdedupe.py:3(dedupe)
    40000    0.005    0.000    0.018    0.000 random.py:294(randrange)
```

`tottime` is time spent *in* the function itself; `cumtime` includes everything it called. Nearly all 1.19 seconds is `dedupe`. Changing `seen` to a `set` (two characters of thinking, a few of typing) drops `dedupe` to 0.004 seconds. For a visual view, `uvx snakeviz` renders a saved profile (`python -m cProfile -o out.prof script.py`) as an interactive chart.

Python 3.15 adds **Tachyon**, a *sampling* profiler in the new `profiling.sampling` module. Instead of instrumenting every call, it peeks at the running program's stack thousands of times a second, so it barely slows the program down and can even attach to a process that's already running: `python -m profiling.sampling run script.py`, or `attach <pid>`. On macOS it needs elevated permissions (it tells you to use `sudo`). The older `profile` module is deprecated in 3.15; use `cProfile` or Tachyon.

#### Vectorize With NumPy

When the hot spot is arithmetic over lots of numbers, move the loop out of Python and into **NumPy**, whose operations run in compiled C over whole arrays at once:

```python
import numpy as np

values = list(range(5_000_000))
array = np.arange(5_000_000, dtype=np.float64)

total = 0.0
for v in values:                 # pure Python: one bytecode trip per number
    total += v * v

total = float(np.dot(array, array))   # one call, the loop runs in C
```

![Horizontal bar chart on a log scale: for loop 130 ms, sum with a generator 131 ms, numpy dot 0.3 ms.](figures/fig03_numpy_vs_loop.svg)

*Figure 4. Sum of five million squares (best of 3, `code/bench_numpy.py`). The NumPy version is roughly 400 times faster.*

#### When It's Still Not Fast Enough

In rough order of effort: a better algorithm or data structure; caching results (`functools.cache`, or tallyho's SQLite cache); vectorizing with NumPy or polars; trying the free-threaded build or processes for parallel work; and finally writing the hot function in a compiled language. **PyO3** with the **maturin** build tool makes Rust extension modules pleasant (it's how polars and pydantic-core are built; *The "Pro Enough" Guide to Rust* covers the language), and Cython or C extensions are the older routes. Also check start-up time for CLI tools: `python -X importtime -c "import mymodule"` shows which imports are slow, which is how tallyho found 0.1 seconds of waste in Section 27.

> **Try It Yourself (8 mins):** Profile this with `cProfile`: a function that builds a string with `s += str(i) + ","` for a million numbers, versus `",".join(str(i) for i in range(1_000_000))`. Which is faster on your machine, and by how much? (Answers vary by machine; the point is to measure, not guess.)

## Part 4: Build "tallyho", From Script to Package

Time to put it all together. Over the next eight sections we'll build **tallyho**, a command-line tool that summarizes web-server access logs: how many requests, which status codes, the busiest pages and clients, and when the server errors spiked. It starts as a 25-line script and ends as a package with tests, types, lint, a config file, a SQLite cache, an HTTP fetch and a JSON mode, installed on your `PATH` with one command.

Everything is in the guide's repo under `code/`: `code/stage1/tally.py` is the first script, `code/tallyho/` is the finished package, and `code/make_sample_logs.py` generates `code/data/access.log`, a fake one-day log of 2,612 lines in the standard **Combined Log Format** (every IP is from the reserved documentation ranges, so none is real). The sample has a few things hidden in it, just as real logs do: a burst of server errors one afternoon, one noisy client hammering the login page at 3 a.m., and two lines of junk.

```mermaid
flowchart LR
    S["source: file, URL or stdin"] --> R["cli.read_source()"]
    R --> C{"cache hit?"}
    C -- yes --> O["render: text or --json"]
    C -- no --> P["parse.iter_records()"]
    P --> M["report.summarize()"]
    M --> K["cache.put()"]
    K --> O
    CFG["config.load_config(): tallyho.toml"] --> R
    CFG --> M
```

### 22. The Quick Script

**The problem:** someone hands you an access log and asks, "Was yesterday normal?" You want numbers in five minutes, not a project.

Each line of the log looks like this:

```text
192.0.2.37 - - [01/Dec/2026:00:11:47 +0000] "GET / HTTP/1.1" 200 7865 "-" "Mozilla/5.0 ..."
```

Client IP, two unused fields, a timestamp in brackets, the request in quotes (method, path, protocol), the status code, the bytes sent, then the referrer and user agent. Splitting on the double-quote character gives us the request and the part right after it. Here's the whole first version:

```python
"""tally.py: count status codes and top pages in a web-server access log."""

import sys
from collections import Counter

statuses = Counter()
pages = Counter()
skipped = 0

with open(sys.argv[1], encoding="utf-8") as log:
    for line in log:
        parts = line.split('"')
        if len(parts) < 3:
            skipped += 1
            continue
        method, path, _proto = parts[1].split()
        status = parts[2].split()[0]
        statuses[status] += 1
        pages[path] += 1

print("Status codes:", dict(sorted(statuses.items())))
print("Top pages:")
for path, count in pages.most_common(5):
    print(f"  {count:5d}  {path}")
print(f"Skipped {skipped} line(s) that didn't look like log entries")
```

```text
$ python3 code/stage1/tally.py code/data/access.log
Status codes: {'200': 2196, '304': 75, '401': 150, '404': 129, '500': 60}
Top pages:
    555  /
    267  /static/app.js
    260  /static/site.css
    227  /index.html
    225  /login
Skipped 2 line(s) that didn't look like log entries
```

That's genuinely useful already: 60 server errors and 150 "401 Unauthorized" responses are worth a look, and `/login` getting nearly as many hits as the home page is suspicious. Everything in it comes from Part 2: a `with` block and explicit encoding (Section 12), `Counter` (Section 7), string splitting and f-string alignment (Section 6).

It's also fragile in ways a quick script is allowed to be. A request line with no protocol would crash the three-way unpack; statuses are strings, so you can't ask "how many are 500 or higher?"; there's no way to choose how many top pages to show; and the logic can't be reused or tested because it's all at module level. **If you only need the answer once, stop here.** This is the Bash-or-Python decision from Section 1 in miniature: a script that does its job and gets thrown away is a success, not a failure. We'll continue because this one is going to be run every morning by a whole team.

> **Try It Yourself (5 mins):** Run `code/stage1/tally.py` on the sample log, then add a third counter for client IPs and print the top three. Which IP stands out, and with how many requests?

### 23. From Script to Project

**The problem:** the script is about to be shared. It needs a real command-line interface, structure you can test, and a way to install it.

#### Make It a Project

```bash
uv init --package tallyho
cd tallyho
uv add requests
uv add --dev pytest pytest-cov ruff mypy types-requests
```

`uv init --package` creates the **src layout** (Section 10) and a `pyproject.toml`, the one file that describes a modern Python project. After a little editing, ours is:

```toml
[project]
name = "tallyho"
version = "0.1.0"
description = "Summarize web-server access logs: status codes, top paths, top clients."
readme = "README.md"
authors = [{ name = "Sam Posten" }]
requires-python = ">=3.12"
dependencies = ["requests>=2.32"]

[project.scripts]
tallyho = "tallyho:main"          # the `tallyho` command calls tallyho.main()

[build-system]
requires = ["uv_build>=0.13.8,<0.14.0"]
build-backend = "uv_build"

[dependency-groups]
dev = ["pytest", "pytest-cov", "ruff", "mypy", "types-requests"]
```

`[project]` is standard metadata every Python packaging tool understands; `dependencies` is what users get; the `dev` group is what *developers* need (users of tallyho don't need pytest). `[project.scripts]` creates a command when the package is installed, and `[build-system]` names the tool that turns the source into an installable wheel (uv's own `uv_build` backend here; Hatchling and setuptools are common alternatives). `requires-python = ">=3.12"` is a promise we'll keep by only using features from 3.12 or older, even though we develop on 3.15.

#### Split It Into Modules With One Job Each

```text
tallyho/
├── pyproject.toml
├── uv.lock
├── src/tallyho/
│   ├── __init__.py     # version + the console-script entry point
│   ├── __main__.py     # lets `python -m tallyho` work
│   ├── cli.py          # argparse, wiring, exit codes
│   ├── parse.py        # text line -> LogRecord
│   ├── report.py       # LogRecords -> Summary -> text or dict
│   ├── config.py       # tallyho.toml            (Section 26)
│   ├── cache.py        # SQLite cache            (Section 27)
│   └── fetch.py        # HTTP download           (Section 28)
└── tests/
```

**Parsing** gets a regular expression and a frozen dataclass (Sections 13 and 18), and a generator so a huge log streams (Section 14):

```python
LINE_RE = re.compile(
    r"(?P<ip>\S+) \S+ \S+ \[(?P<when>[^\]]+)\] "
    r'"(?P<method>[A-Z]+) (?P<path>\S+) [^"]*" '
    r"(?P<status>\d{3}) (?P<size>\d+|-)"
)

@dataclass(frozen=True, slots=True)
class LogRecord:
    """One request from the log."""
    ip: str
    when: datetime
    method: str
    path: str
    status: int
    size: int

def parse_line(line: str) -> LogRecord | None:
    """Parse one log line; return None if it isn't a log entry."""
    m = LINE_RE.match(line)
    if m is None:
        return None
    size = m["size"]
    return LogRecord(
        ip=m["ip"],
        when=datetime.strptime(m["when"], "%d/%b/%Y:%H:%M:%S %z"),
        method=m["method"],
        path=m["path"],
        status=int(m["status"]),
        size=0 if size == "-" else int(size),      # "-" means no body
    )

def iter_records(lines: Iterable[str]) -> Iterator[LogRecord | None]:
    """Yield a LogRecord (or None for junk) for every line, lazily."""
    for line in lines:
        yield parse_line(line)
```

Returning `None` for junk instead of raising is a deliberate design choice: junk lines are *expected* in logs, so they're data, not errors (Section 11's "is a missing key a bug or normal?" question, again).

**Reporting** turns records into a `Summary` dataclass with counters, and separately renders it, so the same numbers can later become text *or* JSON:

```python
def summarize(records: Iterable[LogRecord | None], top: int = 5,
              ignore: Iterable[str] = ()) -> Summary:
    """Tally records into a Summary. None entries count as skipped lines."""
    ...
    for rec in records:
        if rec is None:
            summary.skipped += 1
            continue
        if any(fnmatch(rec.path, pat) for pat in patterns):   # e.g. "/static/*"
            continue
        summary.requests += 1
        summary.bytes_sent += rec.size
        statuses[rec.status] += 1
        paths[rec.path] += 1
        ips[rec.ip] += 1
        if rec.status >= 500:
            errors[rec.when.hour] += 1
    ...
```

**The CLI** is argparse, and `main()` takes an optional `argv` list and *returns* an exit code instead of calling `sys.exit` itself. That one decision makes it testable: a test can call `main(["access.log", "--json"])` and check the result.

```python
def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    ...
    for source in args.sources:
        try:
            results[source] = analyze(source, cfg, top, use_cache)
        except (OSError, FetchError) as e:
            log.error("%s", e)        # a clean one-line message, not a traceback
            status = 1
    ...
    return status
```

Exit codes follow Unix convention: 0 for success, 1 for "some input failed," 2 for a usage or configuration problem, so shell scripts can react (*The "Pro Enough" Guide to Bash Scripting* shows how). `__init__.py` holds the tiny entry point that `[project.scripts]` points at: `raise SystemExit(cli_main())`.

```text
$ uv run tallyho code/data/access.log
== code/data/access.log ==
2,610 requests, 56.2 MB sent, 2 line(s) skipped
Status codes  200: 2196  304: 75  401: 150  404: 129  500: 60
Top paths
     555  /
     267  /static/app.js
     260  /static/site.css
     227  /index.html
     225  /login
Top clients
     150  203.0.113.66
      51  192.0.2.14
      47  192.0.2.10
      47  192.0.2.12
      46  198.51.100.14
Server errors (5xx) peaked at 15:00 UTC with 60
```

There's our noisy client: `203.0.113.66`, with exactly the 150 requests that got 401s. And all 60 server errors came in one hour.

> [!TIP]
> **Commit now.** A project this size belongs in Git from the first `uv init` (which already ran `git init` for you). *The "Pro Enough" Guide to Git & GitHub* covers the workflow; commit `uv.lock` but never `.venv/`.

> **Try It Yourself (8 mins):** `uv run tallyho --help` shows the generated help. Add a `--since HOUR` option that skips records before that hour of the day. Where does the filtering belong, `cli.py` or `report.py`, and why?

### 24. Tests That Earn Their Keep

**The problem:** the team will keep changing tallyho, and every change risks breaking parsing or counting in ways nobody notices until the morning report is wrong.

The test suite lives in `tests/`, with shared fixtures in `conftest.py`:

```python
GOOD = '192.0.2.7 - - [01/Dec/2026:09:14:02 +0000] "GET /about HTTP/1.1" 200 5120 "-" "curl/8.17.0"'

@pytest.fixture
def sample_log() -> Path:
    """The guide's full sample log (2,612 lines)."""
    return Path(__file__).parent / "sample.log"

@pytest.fixture
def no_user_config(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Run in an empty directory with HOME pointed at it, so no real config or cache is used."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("HOME", str(tmp_path))
    return tmp_path
```

That last fixture matters more than it looks. tallyho reads `~/.config/tallyho/config.toml` and writes a cache under `~/.cache`; tests must never touch the real ones, or they'd pass on one laptop and fail on another. `monkeypatch` changes `HOME` for one test and puts it back afterward.

Parsing gets parametrized tests for junk input:

```python
@pytest.mark.parametrize(
    "line",
    [
        "",
        "garbage",
        '192.0.2.7 - - [not a date] "GET / HTTP/1.1" 200 1',
        '192.0.2.7 - - [01/Dec/2026:09:14:02 +0000] "GET / HTTP/1.1" OK 1',
    ],
)
def test_rejects_junk(line: str) -> None:
    assert parse_line(line) is None
```

And this test **failed** on the first run, which is exactly what tests are for. The third line matches the regex's *shape* (something in brackets) but `strptime` can't read `not a date`, so `parse_line` raised `ValueError` instead of returning `None`. One bad line in a 10-million-line log would have crashed the whole run. The fix:

```python
    try:
        when = datetime.strptime(m["when"], TIME_FORMAT)
    except ValueError:  # matched the shape, but the timestamp is nonsense
        return None
```

The CLI tests call `main()` directly and use pytest's capture fixtures:

```python
def test_json_output(sample_log, no_user_config, capsys) -> None:
    assert main([str(sample_log), "--json", "-n", "2"]) == 0
    data = json.loads(capsys.readouterr().out)
    summary = data[str(sample_log)]
    assert summary["statuses"]["500"] == 60
    assert len(summary["top_paths"]) == 2

def test_missing_file_is_an_error_not_a_crash(no_user_config, caplog) -> None:
    assert main(["nope.log"]) == 1
    assert "No such file" in caplog.text
```

The HTTP code is tested against a **real web server running on localhost for the length of one test**, using the standard library's `http.server` in a background thread. No internet, no mocks that drift out of date, and the test exercises the real `requests` code path:

```python
@pytest.fixture
def server(tmp_path: Path) -> Iterator[str]:
    """Serve tmp_path on a free localhost port for the length of one test."""
    (tmp_path / "access.log").write_text("hello log\n", encoding="utf-8")
    handler = partial(QuietHandler, directory=str(tmp_path))
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), handler)   # port 0 = any free port
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{httpd.server_address[1]}"
    httpd.shutdown()          # code after yield is the fixture's cleanup
    httpd.server_close()

def test_404_becomes_fetch_error(server: str) -> None:
    with pytest.raises(FetchError, match="404"):
        fetch_text(f"{server}/missing.log")
```

```text
$ uv run pytest --cov=tallyho --cov-report=term-missing -q
Name                      Stmts   Miss  Cover   Missing
-------------------------------------------------------
src/tallyho/__init__.py       4      2    50%   8-10
src/tallyho/__main__.py       2      2     0%   3-5
src/tallyho/cache.py         34      0   100%
src/tallyho/cli.py           66      2    97%   37, 39
src/tallyho/config.py        42      2    95%   32, 48
src/tallyho/fetch.py         17      0   100%
src/tallyho/parse.py         21      0   100%
src/tallyho/report.py        63      0   100%
-------------------------------------------------------
TOTAL                       249      8    97%
30 passed in 1.26s
```

(That's the snapshot from this stage; the finished suite has 34 tests.) The uncovered lines are the console-script wrapper, `python -m` support, reading standard input (line 37 of `cli.py`), handing a URL to the fetcher from the CLI (line 39; `fetch_text` itself is fully tested), and two config branches. Coverage is telling us *where* to look, and it's your call whether each gap is worth a test. Reading stdin probably is.

> **Try It Yourself (10 mins):** Add a test for the stdin path (`"-"`): use `monkeypatch.setattr("sys.stdin", io.StringIO(GOOD + "\n"))`, call `main(["-", "--no-cache", "--json"])`, and assert the JSON reports one request. Run coverage again and confirm line 37 of `cli.py` is no longer listed as missing.

### 25. Types and Lint, Clean

**The problem:** tests check the cases you thought of. Types and lint check *every* line, including the ones no test reaches, and keep the code consistent as more people touch it.

tallyho turns both up high in `pyproject.toml`: ruff with the `E, F, W, I, B, UP, SIM, RUF` rule families (Section 16), and mypy in `strict` mode (Section 15), which requires every function to be annotated and refuses implicit `Any`. The first run on the freshly split code was honest:

```text
$ uv run ruff format --check .
unformatted: File would be reformatted
  --> src/tallyho/cache.py:38:33
...
4 files would be reformatted, 13 files already formatted

$ uv run mypy src tests
tests/test_fetch.py:19: error: Unused "type: ignore[assignment, method-assign]" comment  [unused-ignore]
tests/test_fetch.py:19: error: "partial[SimpleHTTPRequestHandler]" has no attribute "log_message"  [attr-defined]
Found 2 errors in 1 file (checked 16 source files)
```

The formatting fixes are mechanical: `uv run ruff format .` and they're gone. The mypy error is more interesting. The test had silenced the HTTP server's request logging by assigning a lambda onto a `functools.partial` object, with a `# type: ignore` to hush the checker. mypy pointed out that the assignment didn't even do what it looked like (a `partial` isn't the handler class), and that the ignore comment was hiding the wrong error code. The honest fix is a three-line subclass:

```python
class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        pass  # keep test output clean
```

Ruff caught something later, too. When the month-name lookup was first written as `"Jan Feb Mar ...".split()`, `ruff check --fix` rewrote it into a list literal (rule `SIM905`: splitting a constant string at run time is pointless) and in doing so pushed the line past 100 characters, which `E501` then flagged. Auto-fixes are suggestions; read the diff.

After those fixes, the bar every future change has to clear is three commands:

```text
$ uv run ruff check . && uv run ruff format --check . && uv run mypy src tests
All checks passed!
17 files already formatted
Success: no issues found in 16 source files
```

Here's what strict typing bought in practice. `parse_line` returns `LogRecord | None`, so mypy forces every caller to handle the `None` (junk line) case; you literally can't write `rec.status` without checking first. `Summary.to_dict()` returns `dict[str, Any]` because it's JSON-shaped data, and the cache module returns that same type, so the boundary between "typed Python objects" and "loose JSON" is visible in the code, right where bugs would live.

> [!NOTE]
> **Strict mode on a new project is cheap; on an old one it's a project.** For existing code, start with plain `mypy`, fix what it finds, and ratchet up strictness per module with `[[tool.mypy.overrides]]`.

> **Try It Yourself (5 mins):** In a copy of tallyho, change `summary.requests += 1` in `report.py` to `summary.requests += "1"`. Don't run the tests; run `uv run mypy src`. What does it say, and on which line? Then undo the change.

### 26. A Config File and Real Logging

**The problem:** every user wants different defaults (one team doesn't care about `/static/` files, another wants the top ten, not five), and when something goes wrong, nobody can see what tallyho was doing.

#### A TOML Config File

tallyho looks for `./tallyho.toml`, then `~/.config/tallyho/config.toml`, and uses built-in defaults if neither exists. `--config PATH` overrides the search, and command-line flags beat the file:

```toml
# tallyho.toml
[tallyho]
top = 3
ignore = ["/static/*", "/favicon.ico"]
cache_path = "./tallyho-cache.sqlite3"
```

The loader reads it with `tomllib` into a frozen dataclass, with defaults for anything missing:

```python
@dataclass(frozen=True, slots=True)
class Config:
    top: int = 5
    ignore: tuple[str, ...] = ()
    cache: bool = True
    cache_path: Path = field(default_factory=lambda: Path.home() / ".cache" / "tallyho.sqlite3")
    timeout: float = 10.0
```

The important part is how it fails. A config file is user input, and user input is wrong a lot. Each problem becomes a `ConfigError` with a message that says exactly what to fix, and `main()` turns that into exit code 2:

```text
$ tallyho access.log --config bad.toml
ERROR tallyho: unknown setting(s) in bad.toml: topp
$ tallyho access.log --config bad2.toml
ERROR tallyho: bad2.toml is not valid TOML: Unclosed array (at end of document)
```

Rejecting unknown keys is a small kindness that saves an hour: without it, a typo like `topp = 3` is silently ignored and the user wonders why nothing changed. The tests cover each failure with one `parametrize` table.

One bug worth sharing: the first version computed its list of config locations once, at import time, using `Path.home()`. That meant the tests' `monkeypatch.setenv("HOME", ...)` came too late to affect it, so a developer with a real `~/.config/tallyho/config.toml` would have had tests reading *their* settings. Computing the list inside a function, at call time, fixed it. Anything that depends on the environment should be looked up when it's needed, not when the module loads.

#### Logging With Levels

Each module gets its own logger (`log = logging.getLogger(__name__)`), and `main()` configures logging once, with `-v` for INFO and `-vv` for DEBUG:

```python
level = [logging.WARNING, logging.INFO, logging.DEBUG][min(args.verbose, 2)]
logging.basicConfig(level=level, format="%(levelname)s %(name)s: %(message)s")
```

```text
$ tallyho access.log -vv
DEBUG tallyho.config: loaded config from tallyho.toml
DEBUG tallyho.cache: cache miss dee683b3a6d7
== access.log ==
1,909 requests, 40.3 MB sent, 2 line(s) skipped
Status codes  200: 1518  304: 52  401: 150  404: 129  500: 60
Top paths
     555  /
     227  /index.html
     225  /login
...
```

Because logs go to stderr and the report goes to stdout, `tallyho access.log -vv > report.txt` still writes a clean report while you watch the debug lines. With the static files ignored, the picture is clearer, too: `/login` is now the third-busiest path on the site, which is not what a healthy login page looks like.

> **Try It Yourself (8 mins):** Add a `min_status` setting (default 0) to the config that makes tallyho ignore requests below that status, so `min_status = 400` reports only errors. Add it to `Config`, to the "known keys" check, and to `summarize()`, then add a row to the config test's `parametrize` table for `min_status = "high"`.

### 27. Profile, Then Cache: SQLite to the Rescue

**The problem:** the real production log is 500,000 lines a day, the team runs tallyho on it several times every morning, and it takes over two seconds each time. Not tragic, but the instinct to "add a cache" deserves to be checked against data first (Section 21).

#### Measure

We'll make a big test file by repeating the sample 200 times (522,400 lines, 64 MB) and profile a 50,000-line slice:

```text
$ python -m cProfile -s tottime -m tallyho mid.log --no-cache
   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      225    0.165    0.001    0.165    0.001 {built-in method builtins.compile}
    50811    0.164    0.000    0.290    0.000 _strptime.py:534(_strptime)
   193048    0.040    0.000    0.040    0.000 {method 'match' of 're.Pattern' objects}
    50851    0.035    0.000    0.406    0.000 parse.py:30(parse_line)
        1    0.028    0.028    0.526    0.526 report.py:45(summarize)
```

Two findings. `_strptime` is the biggest cost inside the loop: of the 0.41 s spent in `parse_line`, 0.29 s is converting the timestamp. `datetime.strptime` is general-purpose (it handles any format string, locale month names, and so on), and generality costs time. And `compile` at the top is start-up work, happening once per run regardless of input size. `-X importtime` shows where that goes:

```text
$ python -X importtime -c "import tallyho.cli" 2>&1 | sort -t'|' -k2 -n | tail -2
import time:       463 |     137619 |     requests
import time:       450 |     234530 | tallyho.cli
```

Importing `requests` costs 0.14 s on every run, even though most runs read local files and never touch the network.

#### Fix the Hot Spots

Our timestamps always have the same fixed-width shape (`01/Dec/2026:09:14:02 +0000`), so slicing the string is much cheaper, with `strptime` kept as a fallback for anything unusual:

```python
def parse_when(text: str) -> datetime:
    """Parse '01/Dec/2026:09:14:02 +0000' quickly; fall back to strptime if unusual."""
    try:
        sign = -1 if text[21] == "-" else 1
        offset = timedelta(hours=int(text[22:24]), minutes=int(text[24:26]))
        return datetime(
            int(text[7:11]), MONTHS[text[3:6]], int(text[0:2]),
            int(text[12:14]), int(text[15:17]), int(text[18:20]),
            tzinfo=timezone(sign * offset),
        )  # fmt: skip
    except (IndexError, KeyError, ValueError):
        return datetime.strptime(text, TIME_FORMAT)
```

Hand-written parsers are exactly where subtle bugs hide (time-zone signs, especially), so it got a test that compares it with `strptime` on several inputs, including negative and half-hour offsets:

```python
@pytest.mark.parametrize(
    "text",
    ["01/Dec/2026:09:14:02 +0000", "31/Jan/2027:23:59:59 -0500", "07/Mar/2026:00:00:00 +0530"],
)
def test_fast_timestamp_matches_strptime(text: str) -> None:
    assert parse_when(text) == datetime.strptime(text, TIME_FORMAT)
```

For start-up, `import requests` moved inside `fetch_text()`, so it's only paid when a URL is fetched. (On 3.15 alone, `lazy import requests` at the top of the module would do the same; we need to support 3.12.) `tallyho --version` went from 0.25 s to 0.13 s.

#### Then Cache

Even at half the time, re-analyzing the same unchanged log five times every morning is waste. The cache stores each finished summary in a SQLite table (Section 18), keyed by a SHA-256 hash of the log text *plus* the settings that change the answer (`top`, `ignore`):

```python
def make_key(text: str, settings: dict[str, Any]) -> str:
    """Hash the log text together with the settings that change the result."""
    h = hashlib.sha256(f"tallyho-cache-v{CACHE_FORMAT}\n".encode())
    h.update(text.encode("utf-8"))
    h.update(json.dumps(settings, sort_keys=True).encode("utf-8"))
    return h.hexdigest()
```

Hashing content rather than using file names and modification times means a cache entry can never be stale: change one byte, or one setting, and the key changes. `Cache` is a small class with `get`, `put` and the `__enter__`/`__exit__` pair, so `with Cache(path) as cache:` always closes the connection (Section 14), and `put` runs inside `with self.conn:` so each write is a transaction.

```mermaid
flowchart TD
    A["Read log text"] --> B["key = sha256(format version + text + settings)"]
    B --> C{"SELECT summary WHERE key = ?"}
    C -- "row found" --> D["Summary.from_dict(row)"]
    C -- "no row" --> E["parse + summarize"]
    E --> F["INSERT OR REPLACE (in a transaction)"]
    F --> G["return Summary"]
    D --> G
```

![Bar chart of tallyho run time on a 522,400-line log: 2.30 s with strptime on every line, 1.15 s with the fast timestamp parser, 0.15 s on a cache hit.](figures/fig06_tallyho_speed.svg)

*Figure 5. Measured, not guessed: profiling halved the run time, and the cache cuts repeat runs to start-up plus a hash.*

#### The Bug the Cache Taught Us

Here's a real one from building tallyho. Section 28 changed the shape of `to_dict()` (top paths became `{"path": ..., "count": ...}` objects instead of pairs). The very next run with a warm cache crashed:

```text
  File ".../tallyho/report.py", line 41, in from_dict
    top_paths=[(d["path"], d["count"]) for d in data["top_paths"]],
                ~^^^^^^^^
TypeError: list indices must be integers or slices, not str
```

The cache was faithfully returning summaries written by the *old* code. Every cache, file format and database schema eventually hits this. The fix is a **format version** baked into the key:

```python
# Bump this whenever Summary.to_dict() changes shape, so old entries are ignored.
CACHE_FORMAT = 2
```

Old entries are never matched again (and can be pruned), and a test checks that changing `CACHE_FORMAT` changes the key. Section 34 lists "stale cache" among the usual suspects for exactly this reason.

> **Try It Yourself (8 mins):** Run tallyho twice on the same file with `-vv` and find the "cache miss" and "cache hit" lines. Then open the cache with `sqlite3 ~/.cache/tallyho.sqlite3 "SELECT substr(key,1,12), source, created_at FROM summaries"` (or Python's `sqlite3` module if you don't have the CLI). How many rows are there after you run it again with `-n 3`, and why?

### 28. Fetching Over HTTP and a `--json` Mode

**The problem:** the logs live on a web server, so people copy them down by hand before running tallyho; and the monitoring team wants numbers they can feed to other programs, not a pretty report.

#### Fetch a URL

Any source starting with `http://` or `https://` is downloaded with requests (Section 19), with a timeout from the config, a descriptive User-Agent, and every failure turned into tallyho's own `FetchError`:

```python
def fetch_text(url: str, timeout: float = 10.0) -> str:
    """GET a URL and return its body as text. Raise FetchError on failure."""
    import requests  # imported here: it costs ~0.1 s, and most runs never need it

    headers = {"User-Agent": f"tallyho/{__version__} (+https://example.com/tallyho)"}
    log.info("fetching %s", url)
    try:
        resp = requests.get(url, headers=headers, timeout=timeout)
        resp.raise_for_status()
    except requests.RequestException as e:
        raise FetchError(f"could not fetch {url}: {e}") from e
    resp.encoding = resp.encoding or "utf-8"
    return resp.text
```

You can try it without any real server: `python -m http.server` serves the current directory on port 8000 (here bound to localhost on 8765):

```text
$ python -m http.server 8765 --bind 127.0.0.1 &
$ tallyho http://127.0.0.1:8765/nope.log
ERROR tallyho: could not fetch http://127.0.0.1:8765/nope.log: 404 Client Error: File not found for url: http://127.0.0.1:8765/nope.log
$ echo $?
1
```

A 404, a refused connection and a timeout all become one clean line and exit code 1, never a 40-line traceback. Because `-` means standard input, tallyho also fits into pipelines with tools that already exist: `ssh web1 'cat /var/log/nginx/access.log' | tallyho -` (see *The "Pro Enough" New User's Guide to Linux* for SSH), or `grep "15:4" access.log | tallyho -n 2 -`.

#### Output for Machines: `--json`

The `Summary` dataclass already separates the numbers from their presentation, so JSON output is a few lines in `main()` plus a `to_dict()` that turns integer keys into strings and tuples into small objects (JSON has no tuples, and its object keys must be strings, Section 12):

```python
def to_dict(self) -> dict[str, Any]:
    """Return plain data that json.dumps can handle."""
    data = asdict(self)
    data["statuses"] = {str(k): v for k, v in sorted(self.statuses.items())}
    data["errors_by_hour"] = {str(k): v for k, v in sorted(self.errors_by_hour.items())}
    data["top_paths"] = [{"path": p, "count": n} for p, n in self.top_paths]
    data["top_ips"] = [{"ip": ip, "count": n} for ip, n in self.top_ips]
    return data
```

```text
$ tallyho access.log --json -n 2
{
  "access.log": {
    "requests": 1909,
    "skipped": 2,
    "bytes_sent": 40289089,
    "statuses": {
      "200": 1518,
      "304": 52,
      "401": 150,
      "404": 129,
      "500": 60
    },
    "top_paths": [
      {
        "path": "/",
        "count": 555
      },
      ...
    ],
    "errors_by_hour": {
      "15": 60
    }
  }
}
```

The objects-not-pairs shape costs a few bytes and makes the output self-describing, which is what people consuming it with `jq` will thank you for:

```text
$ tallyho access.log --json | jq '.[] | .top_paths[0]'
{
  "path": "/",
  "count": 555
}
```

A matching `from_dict()` rebuilds a `Summary` (the cache uses it), and a round-trip test, `Summary.from_dict(s.to_dict()) == s`, guarantees the two never drift apart. That's the cheapest valuable test in the whole suite.

> **Try It Yourself (8 mins):** Pipe tallyho's JSON into a ten-line Python script (`json.load(sys.stdin)`) that prints `ALERT` and exits with status 1 if any hour has more than 20 server errors, otherwise prints `OK`. Run `tallyho code/data/access.log --json | python alert.py; echo $?`.

### 29. Ship It: Packaging, `uv tool install` and PyPI

**The problem:** tallyho works on your machine inside `uv run`. Your teammates want to type `tallyho` in any terminal, on any project, without cloning anything.

#### Build a Wheel

A **wheel** (`.whl`) is Python's installable package format: a zip of your code plus metadata. A **source distribution** (sdist, `.tar.gz`) is the source plus what's needed to build it.

```text
$ uv build
Building source distribution...
Building wheel from source distribution...
Successfully built dist/tallyho-0.1.0.tar.gz
Successfully built dist/tallyho-0.1.0-py3-none-any.whl
```

`py3-none-any` means "pure Python, any OS, any CPU": one file works everywhere, because tallyho has no compiled code.

#### Install It as a Tool

```text
$ uv tool install .
 + requests==2.34.2
 + tallyho==0.1.0 (from file:///.../code/tallyho)
 + urllib3==2.8.0
Installed 1 executable: tallyho
$ which tallyho
/home/sam/.local/bin/tallyho
$ tallyho --version
tallyho 0.1.0
```

`uv tool install` gives each tool its **own private virtual environment** and puts just its command on your `PATH` (the same job pipx does). tallyho's copy of requests can never conflict with any project's. `uv tool list` shows installed tools, `uv tool upgrade tallyho` updates one, and `uv tool uninstall tallyho` removes it cleanly. Teammates can install straight from your Git repository (`uv tool install git+https://github.com/<you>/tallyho`), and anyone can try a published tool without installing it at all: `uvx tallyho access.log`.

```mermaid
flowchart LR
    A["pyproject.toml + src/"] --> B["uv build"]
    B --> C["dist/*.whl and *.tar.gz"]
    C --> D["uv publish (or GitHub Actions)"]
    D --> E["PyPI"]
    E --> F["uv tool install tallyho"]
    E --> G["uv add tallyho (as a library)"]
    A --> H["uv tool install . (local)"]
```

#### Publishing to PyPI, in Outline

The **Python Package Index (PyPI)** at pypi.org is where `pip install` and `uv add` find packages. Publishing is a short process, but do it deliberately:

1. **Pick a name nobody has**, and check it on pypi.org first. (Name squatting and look-alike names are a real attack, Section 32.)
2. **Practice on TestPyPI** (test.pypi.org), a separate sandbox index, before the real thing.
3. **Bump `version`** in `pyproject.toml` for every release; PyPI never lets you re-upload the same version. Follow semantic versioning: patch for fixes, minor for features, major for breaking changes.
4. **Use Trusted Publishing.** Instead of storing a PyPI password or API token, you tell PyPI "releases for this project come from this GitHub repository's workflow," and the workflow proves its identity with a short-lived token (OpenID Connect). `uv publish` supports it. No long-lived secret exists to leak.
5. **Write a README** that shows installation and one example, because it becomes your project's PyPI page.

For an internal team tool, you often don't need PyPI at all: installing from the Git repo, or from a private package index your company runs, is normal.

#### What tallyho Became

From a 25-line script to a package of about 430 lines of code plus 280 of tests: a CLI with exit codes, a streaming parser, a config file with helpful errors, leveled logging, a content-addressed SQLite cache with a format version, an HTTP fetch, a JSON mode and 34 passing tests, all typed and linted. None of it needed anything beyond what's in Parts 2 and 3. That's the point of being Pro Enough: not knowing everything, but knowing how the pieces fit.

> **Try It Yourself (8 mins):** Run `uv build` in `code/tallyho`, then unzip the wheel into a scratch folder (`unzip dist/*.whl -d /tmp/wheel`) and find the `entry_points.txt` and `METADATA` files. Which line of `entry_points.txt` came from `[project.scripts]`, and which of your dependencies appear in `METADATA` as `Requires-Dist`?

## Part 5: Python in the Real World

### 30. Data Work: NumPy, pandas, polars and matplotlib

A lot of Python in the wild is data work: load a table, clean it, group it, chart it. Four libraries do most of it, and knowing what each is *for* is more useful than memorizing any of their APIs. (For the statistics that should go *with* the charts, see *The "Pro Enough" Guide to Statistics & Probability*; for when a spreadsheet is the better tool, *The "Pro Enough" Guide to Spreadsheets*.)

| Library | What it is | Reach for it when |
| :--- | :--- | :--- |
| **NumPy** | Fast n-dimensional arrays of numbers, and math over whole arrays | Numeric computing, the foundation the others build on (Section 21's 400× speedup) |
| **pandas** | DataFrames: labeled tables with powerful indexing, grouping, joins, time series | The most common choice; huge ecosystem, every tutorial uses it |
| **polars** | DataFrames written in Rust, with a lazy query engine | Big data on one machine, speed, a stricter and more consistent API |
| **matplotlib** | The standard plotting library | Static charts for reports and papers (every chart in this guide) |

#### pandas: Load, Clean, Group

Here's the hourly picture of tallyho's sample log in pandas (`code/hours_pandas.py`), the kind of thing you'd do in a Jupyter notebook:

```python
import pandas as pd

PATTERN = (r'\[(?P<when>[^\]]+)\] "(?P<method>\S+) (?P<path>\S+) [^"]*" '
           r'(?P<status>\d{3}) (?P<size>\d+)')

lines = pd.Series(LOG.read_text(encoding="utf-8").splitlines())
df = lines.str.extract(PATTERN).dropna()          # one column per named group
df["when"] = pd.to_datetime(df["when"], format="%d/%b/%Y:%H:%M:%S %z")
df["status"] = df["status"].astype(int)
df["size"] = df["size"].astype(int)

hourly = df.groupby(df["when"].dt.hour).agg(
    requests=("status", "size"),
    errors=("status", lambda s: (s >= 500).sum()),
)
print(hourly.loc[13:17])
```

```text
      requests  errors
when
13         208       0
14         214       0
15         258      60
16         182       0
17         157       0
```

The pandas habits that keep you out of trouble: **operate on whole columns, not row by row** (`df["status"] >= 500` compares every row at once; looping with `iterrows()` is slow); **convert types explicitly** right after loading (text that looks like numbers is still text); and know that pandas 3.0 (January 2026) changed two defaults: text columns now get a dedicated string type (you'll see `str` instead of `object` in `df.dtypes`), and **Copy-on-Write** is always on, so a filtered or sliced DataFrame behaves as an independent copy and the old `SettingWithCopyWarning` puzzle is gone.

#### polars: The Same Question, Expression Style

```python
import polars as pl

df = (
    pl.DataFrame({"line": LOG.read_text(encoding="utf-8").splitlines()})
    .select(
        pl.col("line").str.extract(PATTERN, 1).str.to_datetime("%d/%b/%Y:%H:%M:%S %z").alias("when"),
        pl.col("line").str.extract(PATTERN, 3).cast(pl.Int64).alias("status"),
    )
    .drop_nulls()
)
hourly = (
    df.group_by(pl.col("when").dt.hour().alias("hour"))
    .agg(pl.len().alias("requests"), (pl.col("status") >= 500).sum().alias("errors"))
    .sort("hour")
)
```

(Here `PATTERN` uses plain numbered groups; the full script is `code/hours_polars.py`.) Same numbers, different style: polars builds **expressions** (`pl.col(...)...`) that its engine can optimize and run in parallel, and with `pl.scan_csv(...)` it can query files larger than memory. If you're starting fresh and your data is big, polars is a great choice; if you're joining a team or following a course, it's probably pandas. The concepts (columns, filters, group-by, joins) transfer completely.

#### matplotlib: Show It

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6.5, 3.2))
ax.bar(hourly.index, hourly["requests"], color="#2563eb", label="all requests")
ax.bar(hourly.index, hourly["errors"], color="#dc2626", label="5xx errors")
ax.set_xlabel("hour of day (UTC)")
ax.set_ylabel("requests")
ax.legend(frameon=False)
fig.savefig("hours.png", dpi=120)
```

![Bar chart of requests per hour across the day, rising to about 250 in mid-afternoon, with a tall early spike at 3 a.m. labeled as 401s from one client, and a red segment of 60 server errors at 15:00.](figures/fig05_requests_by_hour.svg)

*Figure 6. The sample log by hour. Two stories jump out that a table hides: a login-hammering client at 3 a.m. and an outage at 15:00.*

Use the object-oriented style (`fig, ax = plt.subplots()`, then `ax.something`) rather than the implicit `plt.plot` state machine; it scales to multi-panel figures and functions that draw onto an `ax` you pass in. Label axes with units, start bar charts at zero, and don't use color as the only signal. For interactive or statistical charts, **seaborn** (statistical plots on top of matplotlib) and **Plotly** (interactive, web-based) are the popular next steps.

> **Try It Yourself (10 mins):** Using pandas (or polars) on `code/data/access.log`, find (a) the five client IPs with the most 404 responses, and (b) the total bytes sent per status code. Then chart (b) as a horizontal bar chart. Which status code sent the most bytes, and does that make sense?

### 31. Automation Recipes

Automation is where Python pays for itself fastest: a 30-line script that saves ten minutes a week is worth writing on the first week. Three patterns cover most of it.

#### Recipe 1: Rename a Pile of Files, Safely

```python
"""Lower-case image names, swap spaces for dashes, normalize .jpeg to .jpg. Dry run by default."""

import sys
from pathlib import Path

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png"}

def new_name(p: Path) -> str:
    suffix = p.suffix.lower().replace(".jpeg", ".jpg")
    return p.stem.lower().replace(" ", "-") + suffix

def main(folder: str, apply: bool) -> None:
    for p in sorted(Path(folder).iterdir()):
        if p.suffix.lower() not in IMAGE_SUFFIXES:
            continue
        target = p.with_name(new_name(p))
        if target == p:
            continue
        if target.exists():
            print(f"SKIP {p.name}: {target.name} already exists")
            continue
        print(f"{'RENAME' if apply else 'would rename'} {p.name!r} -> {target.name!r}")
        if apply:
            p.rename(target)

if __name__ == "__main__":
    main(sys.argv[1], apply="--apply" in sys.argv)
```

```text
$ python rename.py photos
would rename 'Holiday Pic.PNG' -> 'holiday-pic.png'
would rename 'IMG 0001.JPG' -> 'img-0001.jpg'
would rename 'IMG 0002.jpeg' -> 'img-0002.jpg'
$ python rename.py photos --apply
RENAME 'Holiday Pic.PNG' -> 'holiday-pic.png'
...
```

The pattern matters more than the specifics: **dry run by default**, print exactly what would change, never overwrite (check `target.exists()`), and only act with an explicit `--apply`. Any script that renames, moves or deletes should work this way. Back up first anyway. (On macOS and Windows, file systems usually ignore case, so `A.JPG` and `a.jpg` count as the same file; the `exists()` check will skip such a rename rather than clobber anything.)

#### Recipe 2: Scrape Politely and Legally

Getting data from a web page is easy; doing it responsibly takes a few more lines. Before you scrape:

- **Look for an API or a data download first.** It's more reliable, and it's the site telling you how it wants to be used.
- **Read the site's terms of service.** Many forbid scraping, and violating them can have legal consequences. Don't scrape content behind a login, personal data, or copyrighted material you intend to republish. When in doubt, ask the site owner.
- **Respect `robots.txt`**, identify yourself with a real User-Agent, and go slowly.

```python
import time
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

AGENT = "pro-enough-bot/1.0 (+mailto:you@example.com)"
robots = RobotFileParser("https://example.com/robots.txt")
robots.read()
delay = robots.crawl_delay(AGENT) or 5        # seconds between requests

for path in ["/blog/", "/admin/users"]:
    url = "https://example.com" + path
    if not robots.can_fetch(AGENT, url):
        print("skipping (disallowed):", url)
        continue
    html = requests.get(url, headers={"User-Agent": AGENT}, timeout=10).text
    soup = BeautifulSoup(html, "html.parser")
    for art in soup.select("article"):
        link = art.select_one("h2 a")
        print(art.time["datetime"], link.get_text(strip=True), link["href"])
    time.sleep(delay)
```

For a robots file that disallows `/admin/` with a 5-second crawl delay, and a page with two `<article>` posts, that prints:

```text
skipping (disallowed): https://example.com/admin/users
2026-12-01 Hello, World /blog/hello-world
2026-12-05 Python Tips /blog/python-tips
```

**BeautifulSoup** (`uv add beautifulsoup4`) parses messy real-world HTML; `select()` takes CSS selectors, the same ones you'd use in a browser's developer tools. Pages that build their content with JavaScript won't have it in the raw HTML; for those, check the browser's network tab for the JSON API the page itself calls, or use a browser-automation tool such as Playwright.

#### Recipe 3: Run It on a Schedule

Python doesn't need its own scheduler; every OS has one. Point it at `uv run` (or a tool installed with `uv tool install`) with **absolute paths**, because scheduled jobs don't get your interactive shell's `PATH` or working directory:

```bash
# Linux/macOS cron: run at 07:15 every weekday, append output to a log
# (edit with: crontab -e)
15 7 * * 1-5  /home/sam/.local/bin/tallyho /var/log/nginx/access.log --json >> /home/sam/reports/daily.jsonl 2>&1
```

| Platform | Scheduler | Notes |
| :--- | :--- | :--- |
| Linux | **cron**, or **systemd timers** | Timers log to `journalctl` and catch up after downtime (*The "Pro Enough" Guide to System Administration*) |
| macOS | **launchd** (a `.plist` in `~/Library/LaunchAgents`) | cron works too, but launchd is Apple's supported way |
| Windows | **Task Scheduler** | Use the full path to `uv.exe` or the tool |
| Cloud/CI | GitHub Actions `schedule:` trigger | Free for small jobs on public repos; good for scraping public data |

A scheduled script should log what it did, exit non-zero on failure, and be safe to run twice. Nobody is watching it.

> **Try It Yourself (10 mins):** Make a scratch folder with five oddly named `.txt` files (spaces, capitals), and adapt the rename recipe to give them `2026-12-09-` style date prefixes from each file's modification time (`datetime.fromtimestamp(p.stat().st_mtime)`). Run it as a dry run first, then with `--apply`.

### 32. Security Basics

Python code runs with all of your permissions: it can read your SSH keys, delete your files and talk to the network. A few habits prevent the classic mistakes. (*The "Pro Enough" Cybersecurity Primer* and *The "Pro Enough" Guide to DevSecOps* go much further.)

#### Never `eval` (or `exec`) Input

`eval(text)` runs `text` as Python code. If any part of `text` comes from a user, a file or the network, they can run *anything*: `__import__('os').system('...')`. To read a Python-literal value (a list, a dict, numbers) safely, use `ast.literal_eval`, which accepts only literals:

```python
import ast

ast.literal_eval("[1, 2, {'a': 3}]")                # [1, 2, {'a': 3}]
ast.literal_eval("__import__('os').getcwd()")
# ValueError: malformed node or string on line 1: Call(...)
```

Better still, use JSON or TOML for data, which can't contain code at all. The same rule applies to `subprocess` with `shell=True` and a string built from input (Section 18), and to SQL built with f-strings instead of `?` placeholders (also Section 18).

#### Never Unpickle Untrusted Data

`pickle` serializes almost any Python object, and **unpickling can run arbitrary code by design**:

```python
import pickle

class Sneaky:
    def __reduce__(self):
        return (print, ("this ran during unpickling!",))

pickle.loads(pickle.dumps(Sneaky()))
# this ran during unpickling!
```

Swap `print` for anything else and you see the problem. Only unpickle data you created yourself and stored somewhere nobody else can write. This applies to anything built on pickle, including some machine-learning model files (prefer the **safetensors** format for model weights where you can; *The "Pro Enough" Guide to Building LLMs* explains why).

#### Keep Secrets Out of Source Code

API keys, passwords and tokens never go in `.py` files, notebooks, or Git history (and once pushed, a secret is compromised even if you delete it in the next commit: rotate it). Read them from the environment:

```python
import os

token = os.environ.get("TALLYHO_TOKEN")
if token is None:
    raise SystemExit("set TALLYHO_TOKEN (see README)")
```

For local development, keep them in a `.env` file that's listed in `.gitignore` (the `python-dotenv` package loads it), or better, a password manager's CLI. When you need to *generate* a secret, use the `secrets` module (`secrets.token_urlsafe(32)`), never `random`, which is predictable by design.

#### Supply-Chain Caution

Every `uv add` runs someone else's code with your permissions. Attackers know it:

- **Typosquatting:** malicious packages with names one keystroke away from popular ones (`reqeusts`, `python-dateutils`) or plausible-sounding variants. **Copy package names from the project's official docs**, and check on pypi.org that the package has the history, maintainers and download activity you'd expect.
- **Pin and lock.** `uv.lock` records exact versions and hashes, so a later compromised release isn't pulled in silently; review lock-file changes in pull requests.
- **Audit for known vulnerabilities.** `uvx pip-audit` (from the Python Packaging Authority) checks installed or locked dependencies against the Python advisory database, and recent uv versions include an experimental `uv audit` that does the same from `uv.lock`:

```text
$ uv audit
Resolved 22 packages in 4ms
Found no known vulnerabilities and no adverse project statuses in 21 packages
```

- **Fewer dependencies, fewer risks.** If the standard library does it (Section 18), use that.
- **Be wary of `curl | sh` and copy-pasted install commands** from anywhere but the official source.

> [!WARNING]
> **AI coding assistants can suggest packages that don't exist.** Attackers register those invented names. Before you `uv add` a package an assistant recommended, confirm it's real, maintained and the one you meant.

> **Try It Yourself (5 mins):** In `code/tallyho`, run `uv audit` (or `uv export --no-dev --no-hashes > req.txt && uvx pip-audit -r req.txt`). Then open `uv.lock` and find the entry for `requests`: which version is pinned, and what does the lock file record about each downloadable file besides its URL?

### 33. Python on a Team: Git, CI and Containers

Code that only runs on your laptop isn't done. Three practices turn a project into something a team can rely on, and each has its own guide in the series; here's the Python-specific part.

#### Version Control

Put the project in Git from day one (*The "Pro Enough" Guide to Git & GitHub*). For Python, **commit** `pyproject.toml`, `uv.lock`, `.python-version`, source and tests; **ignore** `.venv/`, `__pycache__/`, `dist/`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/` and `.coverage` (`uv init` writes a starter `.gitignore`). Committing the lock file is what makes "works on my machine" also work on yours.

#### Continuous Integration

**CI** runs your checks on every push and pull request, so problems are caught by a robot before a human reviews the code. Here's a complete GitHub Actions workflow for tallyho, `.github/workflows/ci.yml`:

```yaml
name: CI
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.12", "3.13", "3.14", "3.15"]
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v10
        with:
          python-version: ${{ matrix.python-version }}
      - run: uv sync --locked
      - run: uv run ruff check .
      - run: uv run ruff format --check .
      - run: uv run mypy src tests
      - run: uv run pytest --cov=tallyho
```

The **matrix** runs the whole suite on every Python version tallyho promises to support (`requires-python = ">=3.12"`), so using a 3.15-only feature by accident fails loudly. `uv sync --locked` refuses to run if `uv.lock` is out of date with `pyproject.toml`. Pin action versions as the official docs show, and check them for updates now and then. (*The "Pro Enough" Guide to DevSecOps* adds security scanning, branch protection and release automation.)

#### Containers

When a Python service has to run the same way on a server as on your laptop, ship it in a container (*The "Pro Enough" Guide to VMs, Docker & Kubernetes*). A minimal, cache-friendly Dockerfile for a uv project:

```dockerfile
FROM python:3.15-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project   # dependencies: cached layer
COPY src ./src
COPY README.md ./
RUN uv sync --locked --no-dev                        # the project itself
ENTRYPOINT ["uv", "run", "--no-sync", "tallyho"]
```

Copying the lock file and installing dependencies *before* copying the source means Docker reuses that slow layer whenever only your code changed. In production, pin the uv image to a specific version instead of `latest`, and run as a non-root user.

> **Try It Yourself (5 mins):** Without running anything, read the CI workflow above and answer: (a) how many jobs run on every push? (b) if a teammate adds a dependency to `pyproject.toml` but forgets to run `uv lock`, which step fails? (c) if someone uses the 3.15-only built-in `frozendict` in `report.py`, which jobs fail, and at which step first?

## Part 6: When Things Break

### 34. My Python Is Broken, Now What?

Most Python problems aren't in your code at all; they're about *which* Python is running, *where* packages went, and *what* the error actually says. Work through this playbook in order, and you'll fix the large majority of them in minutes.

```mermaid
flowchart TD
    A["Something's wrong"] --> B["Read the LAST line of the traceback"]
    B --> C{"ModuleNotFoundError or ImportError?"}
    C -- yes --> D["Which python is running? sys.executable"]
    D --> E{"Is it your project's .venv?"}
    E -- no --> F["Use uv run, or activate .venv, or fix the editor's interpreter"]
    E -- yes --> G["Install into it: uv add / uv sync. Check for a file shadowing the module"]
    C -- no --> H{"Error in your code or a library?"}
    H -- "your code" --> I["Lowest frame in your files: add breakpoint() there"]
    H -- library --> J["Check your arguments, then versions: uv tree"]
```

#### Step 1: Which Python Am I Running?

This answers half of all "but I installed it!" mysteries:

```bash
which -a python python3          # every python on PATH, in order (Windows: where python)
python -c "import sys; print(sys.executable); print(sys.version)"
python -m pip --version          # which Python does THIS pip belong to?
uv run python -c "import sys; print(sys.executable)"   # the project's interpreter
```

If `sys.executable` isn't inside your project's `.venv`, you're running a different interpreter from the one you installed into. The usual culprits: the virtual environment isn't activated in this terminal; the editor is set to a different interpreter (in VS Code, "Python: Select Interpreter"); a Jupyter kernel points at a different environment; or the script's first line (`#!/usr/bin/python3`) names the system Python. **Using `uv run` for everything makes this whole category disappear**, because it always uses the project's environment.

#### Step 2: `ModuleNotFoundError: No module named 'x'`

Work through these in order:

1. **Wrong interpreter?** Step 1.
2. **Not installed in this environment?** `uv add x` (or `python -m pip install x` with the venv active). After a `git pull`, `uv sync` installs what teammates added.
3. **Install name differs from import name.** You `uv add beautifulsoup4` but `import bs4`; `uv add pyyaml`, `import yaml`; `uv add pillow`, `import PIL`. The package's PyPI page shows the import.
4. **Your own module isn't on the path.** Run code as a module from the project root (`python -m tallyho`), install your project into its environment (`uv sync` does this for a packaged project), and use the `src` layout (Section 10).
5. **A file of yours shadows it.** A `requests.py` or `random.py` in your folder (Section 10 shows the message recent Pythons print).

#### Step 3: `error: externally-managed-environment`

You tried to `pip install` into a Python owned by your OS, Homebrew or uv (Section 3). Don't reach for `--break-system-packages`. Make a virtual environment (`uv init` or `uv venv`), or for a command-line tool, `uv tool install x`.

#### Step 4: Version Conflicts

`uv add` failing with "No solution found" means two packages need incompatible versions of a third. Read the explanation uv prints (it names the culprits), then:

- `uv tree` shows who depends on what; `uv tree --invert --package x` shows who pulls in `x`.
- Loosen your own pin if it's too strict (`requests>=2.32`, not `requests==2.32.1`).
- Check whether a newer release of the blocking package has relaxed its requirement (`uv lock --upgrade-package x`).
- A package that doesn't support your Python version yet (common for a few months after each October release) means using the previous Python for that project: `uv python pin 3.14`.

#### Step 5: Encoding Errors

`UnicodeDecodeError: 'utf-8' codec can't decode byte 0x92 in position 1234` means the file's bytes aren't UTF-8. Usually it's an old Windows-1252 export (byte `0x92` is a curly apostrophe there). Options, best first: find out the real encoding and say so (`encoding="cp1252"`); if a few bad bytes don't matter, `errors="replace"`; for CSVs from Excel, try `encoding="utf-8-sig"` (it strips the byte-order mark Excel adds). `UnicodeEncodeError` when *printing* on an old Windows console is fixed by Python 3.15's UTF-8 default or by setting `PYTHONUTF8=1` on older versions.

#### Step 6: Read the Traceback Bottom-Up

From Section 11: the **last line** says what went wrong; the frames above say how you got there. Scroll up to the **lowest frame that's in your own files**; that's nearly always where to start. Modern tracebacks mark the exact sub-expression with `^^^^` and often add a "Did you mean...?" suggestion for misspelled names. Read those; they're usually right.

The errors you'll see most, translated:

| Error | Usually means |
| :--- | :--- |
| `NameError: name 'x' is not defined` | Typo, or used before assignment, or a missing import |
| `AttributeError: 'NoneType' object has no attribute 'x'` | Something returned `None` (a function with no `return`, a failed search) and you used it anyway (Section 15) |
| `TypeError: ... missing 1 required positional argument` | Called with the wrong arguments; or forgot `self` in a method |
| `KeyError: 'x'` | Dict has no such key; use `.get()` if missing is normal |
| `IndexError: list index out of range` | Off-by-one, or an empty list |
| `IndentationError` / `TabError` | Mixed tabs and spaces; let ruff format fix it |
| `RecursionError` | A function calls itself with no base case |
| `ValueError: invalid literal for int()` | Converting text that isn't a number: `"-"`, `""`, `"12 "` (try `.strip()`) |

#### Step 7: It Worked Yesterday

Something changed. Find out what: `git diff` and `git log` for your code; `git diff uv.lock` for dependency versions; `uv run python --version` for the interpreter (did Homebrew upgrade it under your venv? Recreate the venv with `uv sync`). And clear stale state: delete `__pycache__` folders, caches like tallyho's (Section 27), and Jupyter kernels that have been running all day with old imports (restart the kernel).

> [!TIP]
> **When asking for help, include:** the full traceback (as text, not a screenshot), the output of `python -c "import sys; print(sys.executable, sys.version)"`, the command you ran, and the smallest piece of code that still shows the problem. Making that small example fixes the bug yourself about half the time.

> **Try It Yourself (8 mins):** Break things on purpose in a scratch project: (a) `uv init /tmp/brk && cd /tmp/brk && uv add requests`, then run `python3 -c "import requests"` *outside* `uv run`: what happens, and why? (b) Create `requests.py` in that folder with one line `print("me")`, then run `uv run python -c "import requests; print(requests.get)"`. Read the error and explain it. Delete the folder afterward.

### 35. Debugging With `breakpoint()` and pdb

`print()` debugging works, and everyone does it. But when the question is "what is in *all* these variables at the moment it goes wrong?", a debugger answers it in seconds.

#### breakpoint(): Stop Here

Put `breakpoint()` on any line. When execution reaches it, the program pauses and drops you into **pdb**, Python's built-in debugger, with all the local variables live:

```python
def average_size(lines):
    sizes = [int(line.split()[-1]) for line in lines if line.split()[-1] != "-"]
    breakpoint()
    return sum(sizes) / len(sizes)

print(average_size(["GET / 200 512", "GET /x 304 -"]))
print(average_size(["GET /y 304 -"]))
```

```text
> buggy.py(3)average_size()
-> breakpoint()
(Pdb) p sizes
[512]
(Pdb) c
512.0
> buggy.py(3)average_size()
-> breakpoint()
(Pdb) p sizes
[]
(Pdb) p len(lines)
1
(Pdb) c
Traceback (most recent call last):
  ...
ZeroDivisionError: division by zero
```

Second call: every line had `-` for its size, so `sizes` is empty, and the average divides by zero. Now you know what to fix (decide what "average of nothing" should be: `None`, `0`, or a clear `ValueError`).

#### The pdb Commands Worth Memorizing

| Command | Does |
| :--- | :--- |
| `p expr` / `pp expr` | Print (pretty-print) any expression |
| `l` / `ll` | Show the code around here / the whole current function |
| `n` | Next line (step *over* function calls) |
| `s` | Step *into* the function call on this line |
| `r` | Run until the current function returns |
| `c` | Continue until the next breakpoint |
| `w` | Where: the call stack (`u` / `d` move up and down it) |
| `b 42` / `b file.py:42` | Set a breakpoint at a line |
| `interact` | A full Python REPL with the current variables |
| `q` | Quit (stops the program) |

Two more ways in: **post-mortem** debugging, `python -m pdb script.py`, stops at the crash itself so you can inspect the state that caused it; and `uv run pytest --pdb` drops into the debugger at the first failing test, which is the fastest way to understand a test failure.

#### Your Editor's Debugger

VS Code and PyCharm put a graphical front end on the same ideas: click in the gutter to set a breakpoint, press F5 (VS Code) to run under the debugger, and watch variables update in a side panel as you step. Conditional breakpoints ("only stop when `status == 500`") are a superpower in loops that run a million times. Learn your editor's debugger early; it's the single most underused tool in most beginners' kit.

> [!NOTE]
> **Remove `breakpoint()` calls before committing.** A forgotten one hangs a CI job or a server waiting for input that never comes. Ruff's `T100` rule flags them, and `PYTHONBREAKPOINT=0` disables them all at run time.

> **Try It Yourself (8 mins):** Save `buggy.py` above, run it, and use `p`, `ll` and `c` to find the empty-list case yourself. Then fix `average_size` to raise `ValueError("no sized lines")` when `sizes` is empty, remove the `breakpoint()`, and write a pytest test for both behaviors.

### 36. Where to Go Next

You can now install Python sanely, write idiomatic code, test it, type it, lint it, make it fast where it matters, and ship it as a real tool. That's Pro Enough. Where you go from here depends on what you want to build:

| If you want to... | Learn next | Series guide |
| :--- | :--- | :--- |
| Build web APIs and sites | FastAPI or Django, HTTP, SQL | *The "Pro Enough" Guide to Creating & Managing Databases* |
| Analyze data honestly | pandas/polars deeper, statistics, notebooks | *The "Pro Enough" Guide to Statistics & Probability* |
| Do machine learning | NumPy fluency, PyTorch, linear algebra | *The "Pro Enough" Guide to Building LLMs*, *...to Linear Algebra* |
| Automate infrastructure | subprocess, SSH, APIs, scheduling | *The "Pro Enough" Guide to System Administration* |
| Ship and operate services | Containers, CI/CD, observability | *The "Pro Enough" Guide to VMs, Docker & Kubernetes*, *...to DevSecOps* |
| Program hardware | MicroPython on a microcontroller, a Raspberry Pi | *The "Pro Enough" Guide to Embedded Electronics: ESP32, Raspberry Pi & Arduino* |
| Make Python faster | Profiling, NumPy, Rust extensions with PyO3 | *The "Pro Enough" Guide to Rust* |

And three habits that will compound for years: **read good code** (the standard library's own source is a short click away in your editor, and the `requests`, `rich` and `httpx` codebases are very readable); **write small tools for yourself** whenever something is tedious (each one teaches you a library); and **read the "What's New" page every October**, which takes twenty minutes and keeps you current with the language.

> **Try It Yourself (15 mins):** Pick one tedious thing you did on a computer this week (renaming, copying, reformatting, checking a web page) and write a Python script for it, using a PEP 723 header so it runs with `uv run`. Give it a dry-run mode, a `--help`, and one test. Then use it.

## Appendix A: The "Pro Enough" Python Cheat Sheet

### Setup and Environments (uv)

| I want to... | Command | Note |
| :--- | :--- | :--- |
| Install uv | The official installer (Section 2), or `brew install uv` | Windows: `winget install --id=astral-sh.uv -e` |
| Install a Python | `uv python install 3.15` | `3.15t` for the free-threaded build |
| Pin a project's Python | `uv python pin 3.14` | Writes `.python-version` |
| New project | `uv init name` | `--no-package` for a single-file layout |
| Add a dependency | `uv add requests` | `--dev` for dev-only tools |
| Remove a dependency | `uv remove requests` | |
| Sync env to lock file | `uv sync` | `--locked` in CI: fail if the lock is stale |
| Upgrade one package | `uv lock --upgrade-package requests` | |
| Run in the project env | `uv run python script.py` / `uv run pytest` | No activation needed |
| One-off script with deps | `uv run --with rich script.py` | Or a PEP 723 header + `uv add --script` |
| Run a tool once | `uvx ruff check .` | Throwaway environment |
| Install a CLI tool | `uv tool install tallyho` | Own venv, command on `PATH` |
| See dependency tree | `uv tree` | `--invert --package x`: who needs x? |
| Build / publish | `uv build` / `uv publish` | Use Trusted Publishing from CI |
| Classic venv | `python -m venv .venv` then `source .venv/bin/activate` | Windows: `.venv\Scripts\activate` |
| Classic install | `python -m pip install x` | Always `python -m pip`, never bare `pip` |

### Core Syntax

| I want to... | Syntax | Note |
| :--- | :--- | :--- |
| Format a string | `f"{name:>8} {n:,} {x:.2f} {r:.1%} {x=}"` | Align, separators, precision, percent, debug |
| Slice | `s[start:stop:step]`, `s[-3:]`, `s[::-1]` | `stop` excluded |
| Unpack | `a, b = pair`, `first, *rest = items` | |
| Loop with index | `for i, x in enumerate(xs, start=1):` | |
| Loop over two lists | `for a, b in zip(xs, ys):` | `strict=True` to insist on equal length |
| Build a list / dict | `[f(x) for x in xs if ok(x)]`, `{k: v for k, v in pairs}` | `( ... )` for a lazy generator |
| Assign in an expression | `if (n := len(xs)) > 10:` | Walrus |
| Match structure | `match x:` / `case {"type": "key", "key": str(k)}:` | `case _:` is the default |
| Keyword-only args | `def f(a, *, timeout=10):` | |
| Safe mutable default | `def f(xs=None): xs = [] if xs is None else xs` | Never `xs=[]` |
| Is it None? | `if x is None:` | Not `== None` |
| Catch and re-raise with context | `except KeyError as e: raise ConfigError(...) from e` | |
| Guarantee cleanup | `with open(p, encoding="utf-8") as f:` | Files, locks, connections |
| Data class | `@dataclass(frozen=True, slots=True)` | `field(default_factory=list)` |
| Generator | `def gen(): yield x` | Streams; one pass only |
| Decorator | `@functools.wraps(func)` inside the wrapper | |
| Script guard | `if __name__ == "__main__": main()` | |
| Type hint | `def f(xs: list[int], name: str = "x") -> dict[str, int]:` | "Or None" is a union with a pipe (Section 15) |

### Files and Data

| I want to... | Code | Note |
| :--- | :--- | :--- |
| Build a path | `Path("logs") / "today.log"` | `from pathlib import Path` |
| Read / write text | `p.read_text(encoding="utf-8")`, `p.write_text(s, encoding="utf-8")` | `errors="replace"` for dirty input |
| Find files | `Path(".").rglob("*.py")` | |
| Make folders | `p.mkdir(parents=True, exist_ok=True)` | |
| Read CSV | `csv.DictReader(open(p, newline="", encoding="utf-8"))` | Values are strings |
| JSON | `json.loads(s)`, `json.dumps(obj, indent=2)` | `load`/`dump` for files |
| TOML | `tomllib.load(open(p, "rb"))` | Read-only; binary mode |
| SQLite | `con.execute("... WHERE id = ?", (x,))` | Always placeholders |
| Time zones | `datetime.now(timezone.utc)`, `.astimezone(ZoneInfo("Europe/London"))` | Store UTC |
| Run a command | `subprocess.run(["git", "status"], capture_output=True, text=True, check=True)` | List, not a string |

### Quality Tools

| Job | Command |
| :--- | :--- |
| Lint (and auto-fix) | `uv run ruff check .` (`--fix`) |
| Format | `uv run ruff format .` (`--check` in CI) |
| Explain a rule | `uvx ruff rule B006` |
| Type check | `uv run mypy src tests`, `uvx ty check`, or `uvx pyright` |
| Test | `uv run pytest -q` (`-x` stop at first failure, `-k name` filter, `--pdb` debug) |
| Coverage | `uv run pytest --cov=pkg --cov-report=term-missing` |
| Vulnerability audit | `uv audit` (experimental) or `uvx pip-audit` |
| Time a snippet | `python -m timeit -s "setup" "stmt"` |
| Profile | `python -m cProfile -s cumtime script.py`; 3.15: `python -m profiling.sampling run script.py` |
| Slow imports | `python -X importtime -c "import pkg"` |
| Debug | `breakpoint()` in code; `python -m pdb script.py` |

### "My Python Is Broken" Quick Checks

| Symptom | First command |
| :--- | :--- |
| `ModuleNotFoundError` | `python -c "import sys; print(sys.executable)"` |
| `externally-managed-environment` | Use `uv init` / `uv venv` / `uv tool install`, not `--break-system-packages` |
| Works for you, not for a teammate | `uv sync`, then compare `uv run python --version` |
| Dependency conflict | Read uv's explanation, then `uv tree` |
| `UnicodeDecodeError` | Find the real encoding; try `cp1252` or `utf-8-sig` |
| Worked yesterday | `git diff`, `git diff uv.lock`, clear caches |

## Appendix B: The "Pro Enough" Glossary

### Symbols
- **`__init__`:** The method that sets up a new object of a class; `self` is the object being created.
- **`__init__.py`:** The file that marks a folder as a regular package and runs when the package is first imported.
- **`__main__` / `__name__`:** Every module's `__name__` is its import name, or `"__main__"` when run directly; `__main__.py` lets `python -m package` work.

### A
- **API (Application Programming Interface):** The functions, classes or HTTP endpoints a library or service offers to other code.
- **argparse:** The standard-library module for command-line arguments, options and `--help`.
- **ast.literal_eval:** Safely evaluates a string containing only Python literals (numbers, strings, lists, dicts...), never code.
- **Astral:** The company behind uv, ruff and ty, acquired by OpenAI in 2026; the tools remain open source.
- **asyncio:** The standard-library framework for concurrent I/O with `async def` and `await` on a single thread.
- **Atomic write:** Writing to a temporary file then renaming it over the original, so readers never see a half-written file.
- **Attribute:** A named value attached to an object, accessed with a dot: `acct.balance`.

### B
- **BeautifulSoup (beautifulsoup4, bs4):** A third-party library for parsing HTML and extracting data with CSS selectors.
- **Big-O notation:** A way to describe how work grows with input size: O(1), O(log n), O(n), O(n log n), O(n²).
- **Black:** An opinionated Python formatter; `ruff format` produces Black-compatible output.
- **bool:** The type of `True` and `False`; a subclass of `int`.
- **breakpoint():** A built-in that pauses the program and opens the debugger (pdb by default).
- **Build backend:** The tool named in `[build-system]` that turns a project into a wheel and sdist (uv_build, Hatchling, setuptools).
- **Bytecode:** The low-level instructions CPython compiles your source into before running; cached in `__pycache__`.
- **bytes:** An immutable sequence of raw bytes (0–255), as opposed to `str` text.

### C
- **Cache:** Stored results reused to avoid recomputing; tallyho's is a SQLite table keyed by a content hash.
- **CI (Continuous Integration):** Automatically running lint, type checks and tests on every push or pull request.
- **Class:** A blueprint for objects that bundles data (attributes) with behavior (methods).
- **Click / Typer:** Popular third-party libraries for building command-line interfaces.
- **Closure:** An inner function that remembers variables from the function that created it.
- **Combined Log Format:** The standard web-server access-log line format (IP, time, request, status, size, referrer, user agent).
- **Comprehension:** A one-expression loop that builds a list, dict or set: `[x * 2 for x in xs]`.
- **concurrent.futures:** Standard-library module with `ThreadPoolExecutor` and `ProcessPoolExecutor`.
- **Context manager:** An object used with `with` that runs setup on entry and guaranteed cleanup on exit.
- **Copy-on-Write (CoW):** pandas 3.0's always-on behavior where derived DataFrames act as independent copies.
- **Counter:** A `collections` dict subclass for counting things, with `most_common()`.
- **Coverage:** The share of code lines executed by tests; measured with pytest-cov / coverage.py.
- **cp1252 (Windows-1252):** A legacy Western-European text encoding common in old Windows files and exports.
- **cProfile:** The standard-library deterministic profiler that times every function call.
- **CPython:** The reference implementation of Python, written in C, from python.org.
- **cron:** The classic Unix scheduler for running commands at set times.
- **CSV (Comma-Separated Values):** A plain-text table format; read with the `csv` module.
- **CUDA:** NVIDIA's platform for running computations on GPUs, used under the hood by ML libraries.
- **CWI (Centrum Wiskunde & Informatica):** The Dutch research institute where Guido van Rossum created Python.
- **Cython:** A language and compiler for writing C extensions for Python with Python-like syntax.

### D
- **Dataclass:** A class whose `__init__`, `__repr__` and `__eq__` are generated from annotated fields by `@dataclass`.
- **DataFrame:** A labeled, column-oriented table, as in pandas and polars.
- **datetime:** The standard-library module for dates, times and durations (`timedelta`).
- **Decimal:** The `decimal` module's exact base-10 number type, used for money.
- **Decorator:** A function that wraps another function or class, applied with `@name` above a `def`.
- **defaultdict:** A `collections` dict that creates a default value for missing keys.
- **Dependency group:** A named set of extra dependencies in `pyproject.toml`, such as `dev`, not installed for end users.
- **deque:** A `collections` double-ended queue; with `maxlen` it keeps only the latest items.
- **dict:** Python's built-in key-to-value mapping; insertion-ordered and fast to look up.
- **Docker / container:** A packaged, isolated runtime environment for shipping an application with its dependencies.
- **Docstring:** A string literal right after a `def` or `class` that documents it; shown by `help()`.
- **Duck typing:** Using an object by what it can do (its methods) rather than its declared class.
- **Dunder method:** A "double underscore" method like `__repr__` or `__len__` that hooks into Python syntax.
- **Dynamic typing:** Types belong to objects, not names; a name can refer to any type over time.

### E
- **EAFP (Easier to Ask Forgiveness than Permission):** The Python habit of trying an operation and handling the exception.
- **Encoding:** The rule for turning text into bytes and back; UTF-8 is the standard.
- **Entry point / console script:** A command created at install time from `[project.scripts]` that calls a Python function.
- **enumerate:** A built-in that yields `(index, item)` pairs while looping.
- **Environment variable:** A named value passed to a process by the OS (`os.environ`); the right home for secrets.
- **eval / exec:** Built-ins that run strings as Python code; never use them on untrusted input.
- **Exception:** An object raised to signal an error, caught with `try`/`except`.
- **ExceptionGroup / except\*:** A bundle of several exceptions (3.11+), handled with `except*`, common with `TaskGroup`.
- **Exit code:** The integer a program returns to the OS: 0 for success, non-zero for failure.
- **Externally managed environment:** A Python installation that refuses `pip install` (PEP 668) because a package manager owns it.

### F
- **FastAPI / Django / Flask:** Popular Python web frameworks.
- **Fixture:** In pytest, a function that provides setup (and teardown) to tests that name it as a parameter.
- **float:** A 64-bit IEEE 754 binary floating-point number; not exact for decimals like 0.1.
- **fnmatch:** Standard-library shell-style wildcard matching (`"/static/*"`), used by tallyho's ignore list.
- **Format spec:** The part after `:` in an f-string field controlling width, alignment, precision and separators.
- **Formatter:** A tool that rewrites code layout consistently (`ruff format`).
- **Free-threaded build:** An optional CPython build without the GIL (`python3.15t`), officially supported since 3.14.
- **frozendict:** An immutable, hashable dict built into Python 3.15.
- **frozenset:** An immutable, hashable set.
- **f-string:** A string literal prefixed with `f` that evaluates `{expressions}` and applies format specs.
- **functools:** Standard-library tools for functions: `cache`, `lru_cache`, `partial`, `reduce`, `wraps`.

### G
- **Generator:** A function using `yield` that produces values lazily, one at a time; also a `( ... for ... )` expression.
- **GIL (Global Interpreter Lock):** The lock in standard CPython that lets only one thread run Python bytecode at a time.
- **Git / GitHub / GitHub Actions:** Version control, a hosting service for Git repositories, and its CI system.
- **GraalPy:** A Python implementation that runs on the GraalVM (Java) platform.
- **groupby:** Grouping rows by a key; in pandas/polars a core operation, in `itertools` a consecutive-run grouper.

### H
- **hashlib:** Standard-library cryptographic hashes such as SHA-256.
- **Hatchling:** A popular build backend for Python packages.
- **Homebrew:** A package manager for macOS and Linux (`brew`).
- **HTTP (Hypertext Transfer Protocol):** The request/response protocol of the web; status codes like 200, 404 and 500.
- **HTTP/2:** A newer, more efficient version of the HTTP protocol; supported by httpx.
- **http.server:** A standard-library basic web server; `python -m http.server` serves the current folder.
- **httpx:** A third-party HTTP client with a requests-like API plus async and HTTP/2.

### I
- **IDE (Integrated Development Environment):** An editor with debugging, refactoring and project tools, such as PyCharm.
- **IEEE 754:** The international standard for binary floating-point numbers that Python's `float` follows.
- **Immutable:** Cannot be changed after creation: ints, floats, strings, tuples, frozensets, frozendicts.
- **Import system:** How `import` finds modules on `sys.path`, runs them once and caches them in `sys.modules`.
- **Inheritance:** A class reusing and overriding another class's methods; `super()` calls the parent's version.
- **Inline script metadata (PEP 723):** A `# /// script` comment block declaring a single file's Python version and dependencies.
- **int:** Python's arbitrary-precision integer type.
- **Iterable / iterator:** Anything `for` can loop over / the object that hands out items via `next()` until `StopIteration`.
- **itertools:** Standard-library building blocks for iterators: `batched`, `pairwise`, `chain`, `product`, `islice`.

### J
- **JAX:** A Google library for numerical computing and machine learning with automatic differentiation.
- **JIT (Just-In-Time) compiler:** Compiles hot code to machine code while running; CPython's is experimental and improved in 3.15.
- **jq:** A command-line JSON processor, handy with tallyho's `--json` output.
- **JSON (JavaScript Object Notation):** A text format for data exchange: objects, arrays, strings, numbers, booleans, null.
- **Jupyter / JupyterLab / notebook:** A browser-based environment mixing code cells, output and notes (`.ipynb` files).

### K
- **Keyword argument:** An argument passed by name (`timeout=3`); keyword-only parameters follow a bare `*`.
- **kwargs / args:** By convention, `**kwargs` collects extra keyword arguments into a dict and `*args` extra positional ones into a tuple.

### L
- **Lambda:** A small anonymous single-expression function: `lambda s: len(s)`.
- **launchd:** macOS's service and job scheduler.
- **Lazy import:** Python 3.15's `lazy import x`, which defers loading a module until it is first used.
- **LBYL (Look Before You Leap):** Checking conditions before acting; the opposite of EAFP.
- **LEGB:** The name lookup order: Local, Enclosing, Global, Built-in.
- **Linter:** A tool that flags likely bugs and style problems (ruff).
- **list:** Python's built-in ordered, mutable sequence.
- **Lock file:** A file recording exact versions (and hashes) of every dependency for reproducible installs (`uv.lock`).
- **logging:** The standard-library module for leveled, configurable diagnostic messages.

### M
- **match / case:** Structural pattern matching (3.10+), branching on the shape and content of data.
- **matplotlib:** The standard Python plotting library.
- **maturin:** A build tool for Python packages written in Rust with PyO3.
- **Method:** A function defined in a class, called on an instance: `acct.deposit(50)`.
- **MicroPython:** A lean Python implementation for microcontrollers.
- **Module:** A single `.py` file of Python code that can be imported.
- **monkeypatch:** A pytest fixture that temporarily changes attributes, environment variables or the working directory.
- **Mutable:** Can be changed in place: lists, dicts, sets, most objects.
- **Mutable-default trap:** The bug where a default like `basket=[]` is shared across calls because defaults are evaluated once.
- **mypy:** The original static type checker for Python.

### N
- **namedtuple:** A `collections` factory for lightweight immutable records with named fields.
- **Narrowing:** A type checker's refinement of a type after a check like `if x is None: return`.
- **None:** Python's "no value" object; the return value of functions without `return`.
- **NumPy:** The foundational library for fast numeric arrays and vectorized math.

### O
- **Object:** Every value in Python: it has an identity, a type and a value; names refer to objects.
- **OIDC (OpenID Connect):** The identity standard Trusted Publishing uses to prove a CI job's identity to PyPI.
- **OpenAI:** An AI company; it acquired Astral in 2026.

### P
- **Package (distribution):** An installable project published as a wheel or sdist, such as `requests` on PyPI.
- **Package (import package):** A folder of modules, usually with `__init__.py`.
- **pandas:** The most widely used DataFrame library for data analysis.
- **Parametrize:** pytest's `@pytest.mark.parametrize`, running one test once per row of inputs.
- **pathlib / Path:** The standard-library object-oriented file path API.
- **pdb:** Python's built-in command-line debugger.
- **PEP (Python Enhancement Proposal):** The design document process for changes to Python.
- **pickle:** The standard-library object serializer; unpickling untrusted data can run arbitrary code.
- **Pillow (PIL):** The standard third-party imaging library; installed as `pillow`, imported as `PIL`.
- **pip:** The standard package installer; run it as `python -m pip`.
- **pip-audit:** A tool from the Python Packaging Authority that checks dependencies for known vulnerabilities.
- **pipx:** A tool that installs Python command-line apps in isolated environments; `uv tool` does the same job.
- **Playwright:** A browser-automation library, useful for pages built by JavaScript.
- **Plotly:** A library for interactive, web-based charts.
- **polars:** A fast DataFrame library written in Rust with a lazy, expression-based API.
- **PowerShell:** Microsoft's command shell, the default terminal shell on Windows.
- **pre-commit:** A framework for running checks such as ruff automatically before each Git commit.
- **Process:** A running program with its own memory; `ProcessPoolExecutor` uses several for parallel CPU work.
- **profiling.sampling (Tachyon):** Python 3.15's low-overhead sampling profiler.
- **Property:** A method exposed as an attribute with `@property`.
- **Protocol:** A `typing` class describing required methods, enabling checked duck typing.
- **py (Python install manager):** python.org's Windows installer and version launcher (`py install 3.15`, `py list`).
- **PyCharm:** JetBrains' Python IDE; one product with a free core tier and paid Pro features.
- **pydantic / pydantic-core:** A popular data-validation library whose core is written in Rust.
- **pyenv:** A classic tool for installing and switching between Python versions.
- **Pylance:** Microsoft's Python language server for VS Code, built on Pyright.
- **PyO3:** A Rust library for writing Python extension modules in Rust.
- **PyPI (Python Package Index):** The public repository at pypi.org where packages are published.
- **pyproject.toml:** The standard file describing a Python project's metadata, dependencies, build backend and tool settings.
- **PyPy:** An alternative Python implementation with a JIT compiler.
- **Pyright:** Microsoft's fast static type checker.
- **pytest / pytest-cov:** The standard third-party test runner / its coverage plugin.
- **python-dotenv:** A library that loads environment variables from a `.env` file.
- **PYTHONUTF8 / UTF-8 mode:** A setting forcing UTF-8 as the default text encoding; the default from 3.15.
- **PyTorch:** The most widely used deep-learning framework, driven from Python.
- **PyYAML (yaml):** The common YAML library; installed as `pyyaml`, imported as `yaml`.

### R
- **Raw string:** A string literal `r"..."` in which backslashes are not escapes.
- **re / regular expression:** A pattern language for matching text; Python's module is `re`.
- **REPL (Read-Eval-Print Loop):** The interactive Python prompt.
- **requests:** The classic third-party HTTP client library.
- **requires-python:** The `pyproject.toml` field declaring which Python versions a project supports.
- **rich:** A third-party library for colorful, formatted terminal output.
- **robots.txt:** A file where websites state which paths automated clients may access.
- **ruff:** A fast Rust-based Python linter and formatter from Astral.
- **Rust:** A compiled, memory-safe systems language used for many modern Python tools.

### S
- **safetensors:** A model-weights file format that can't execute code when loaded, unlike pickle.
- **SciPy:** A library of scientific algorithms (optimization, statistics, signal processing) built on NumPy.
- **Scope:** Where a name is visible; see LEGB.
- **sdist (source distribution):** A `.tar.gz` of a project's source plus what's needed to build it.
- **seaborn:** A statistical plotting library built on matplotlib.
- **secrets:** The standard-library module for cryptographically secure random tokens.
- **Semantic versioning:** MAJOR.MINOR.PATCH numbering: breaking changes, features, fixes.
- **Session (requests):** An object reusing connections, headers and cookies across many requests.
- **set:** Python's built-in unordered collection of unique, hashable items with fast membership tests.
- **SHA-256:** A cryptographic hash function producing a 256-bit fingerprint of data; tallyho uses it for cache keys.
- **Shadowing:** A local file or name hiding a module or built-in with the same name.
- **site-packages:** The folder inside an environment where installed packages live.
- **Slice:** A sub-sequence `s[start:stop:step]`.
- **Slots:** `slots=True` / `__slots__`: a fixed attribute layout that makes objects smaller and faster.
- **snakeviz:** A browser-based viewer for cProfile output.
- **SQLite / sqlite3:** A file-based SQL database engine / the standard-library module that talks to it.
- **src layout:** Keeping a package under `src/` so tests import the installed package.
- **Standard library:** The modules that ship with Python itself.
- **Steering Council:** The five elected core developers who decide on major changes to Python.
- **str:** Python's immutable Unicode text type.
- **Strong typing:** Python refuses implicit conversions between unrelated types (`"3" + 4` is an error).
- **Stub package:** Type information for a library published separately, such as `types-requests`.
- **subprocess:** The standard-library module for running other programs.
- **Supply-chain attack:** Compromising software by tampering with its dependencies (typosquatting, hijacked packages).
- **sys.executable / sys.path / sys.modules:** The running interpreter's path / where imports are searched / the cache of imported modules.
- **systemd timer:** Linux's modern alternative to cron for scheduled jobs.

### T
- **Task Scheduler:** Windows' built-in job scheduler.
- **TaskGroup:** `asyncio.TaskGroup` (3.11+), runs tasks together and cancels the rest if one fails.
- **Template string (t-string):** A `t"..."` literal (3.14+) producing a `Template` object so libraries can process inserted values safely.
- **TestPyPI:** A separate sandbox package index for practicing uploads.
- **Thread:** A separate flow of execution within one process; `ThreadPoolExecutor` manages a pool of them.
- **timeit:** The standard-library module for timing small code snippets.
- **TOML (Tom's Obvious Minimal Language):** A human-friendly config file format; read with `tomllib`.
- **tomli-w:** A third-party library for writing TOML.
- **Traceback:** The report Python prints for an unhandled exception, read bottom-up.
- **Trusted Publishing:** Publishing to PyPI from CI using short-lived OIDC tokens instead of stored secrets.
- **Truthiness:** Whether a value counts as true in an `if`: empty and zero values are falsy.
- **tuple:** Python's built-in ordered, immutable sequence.
- **ty:** Astral's Rust-based type checker and language server (1.0 in December 2026).
- **Type checker:** A tool that verifies type hints without running the code (mypy, Pyright, ty).
- **Type hint / annotation:** Optional notation like `x: int` or `-> str` describing expected types.
- **Typosquatting:** Publishing malicious packages under names similar to popular ones.
- **tzdata:** A package supplying the IANA time-zone database where the OS lacks one (Windows).

### U
- **Unicode:** The universal character set; Python `str` holds Unicode text.
- **unicodedata:** Standard-library module for Unicode character properties and normalization (NFKD).
- **UTF-8:** The dominant Unicode encoding; Python 3.15's default for text files.
- **uv:** Astral's Rust-based tool for Python versions, virtual environments, dependencies, tools and packaging.
- **uv_build:** uv's own build backend for pure-Python packages.
- **uv.lock:** uv's cross-platform lock file of exact dependency versions and hashes.
- **uvx:** Shorthand for `uv tool run`: run a tool in a temporary environment.

### V
- **Vectorize:** Replace a Python loop with an operation over a whole array in compiled code (NumPy, pandas, polars).
- **venv / virtual environment:** A folder with its own `site-packages` and a pointer to an interpreter, isolating one project's packages.
- **VS Code (Visual Studio Code):** Microsoft's free code editor; with the Python extension, the most common Python editor.

### W
- **Walrus operator:** `:=`, assignment inside an expression.
- **Web scraping:** Extracting data from web pages programmatically; check terms of service and robots.txt first.
- **Wheel:** The `.whl` installable package format; `py3-none-any` means pure Python for any platform.
- **winget:** Windows' command-line package manager.
- **with statement:** Syntax that uses a context manager to guarantee cleanup.

### Y
- **yield:** The keyword that makes a function a generator, handing out one value and pausing.

### Z
- **zip:** A built-in that loops over several iterables in parallel.
- **zoneinfo:** The standard-library module providing IANA time zones (`ZoneInfo("Asia/Tokyo")`).

## Appendix C: Where to Learn More

### Books

- **Fluent Python, 2nd ed.** (Luciano Ramalho, O'Reilly): the best deep dive into how Python really works, once you know the basics.
- **Python Crash Course, 3rd ed.** (Eric Matthes, No Starch Press): a gentle, project-based start if Part 2 went fast.
- **Automate the Boring Stuff with Python, 3rd ed.** (Al Sweigart, No Starch Press): the classic automation book, free to read online.
- **Effective Python, 3rd ed.** (Brett Slatkin, Addison-Wesley): short, numbered items of hard-won best practice.
- **Python Testing with pytest, 2nd ed.** (Brian Okken, Pragmatic Bookshelf): everything about fixtures, parametrize and plugins.
- **Python for Data Analysis, 3rd ed.** (Wes McKinney, O'Reilly): by pandas' creator; free to read online.
- **Robust Python** (Patrick Viafore, O'Reilly): type hints and design for code that lasts.
- **High Performance Python, 2nd ed.** (Micha Gorelick and Ian Ozsvald, O'Reilly): profiling, NumPy, compiled extensions and concurrency.

### Official Docs and References

- **docs.python.org**: the tutorial, the library reference, and every release's "What's New" page.
- **docs.astral.sh**: documentation for uv, ruff and ty.
- **packaging.python.org**: the Python Packaging User Guide (pyproject.toml, building, publishing).
- **docs.pytest.org**, **mypy.readthedocs.io**, **typing.python.org**: pytest, mypy and the typing specification and guides.
- **peps.python.org**: the PEPs themselves, including PEP 8 (the style guide).
- **devguide.python.org/versions**: which Python versions are supported, and until when.

### Sites, Newsletters and Podcasts

- **Real Python** (realpython.com): high-quality tutorials on nearly every topic in this guide.
- **Python Developer Tooling Handbook** (pydevtools.com): practical, current notes on uv, ruff, type checkers and packaging.
- **Talk Python To Me** and **Python Bytes**: long-running podcasts on the Python world.
- **Simon Willison's Weblog** (simonwillison.net): frequent, hands-on notes about Python tooling and AI.

### YouTube

- **ArjanCodes**: software design and clean code in Python.
- **mCoding**: concise, technically precise videos on Python internals and gotchas.
- **Corey Schafer**: thorough tutorials on the fundamentals and popular libraries.
- **PyCon US** and **EuroPython** channels: conference talks from core developers and practitioners.

### Communities

- **discuss.python.org**: the official forum, where language changes are debated.
- **r/learnpython**: friendly help for beginners (read the FAQ first).
- **Python Discord**: a large, active chat community with help channels.
- **Local Python user groups and PyCon/PyData conferences**: many publish talks for free.

### Practice

- **Exercism** (Python track): exercises with free mentor feedback.
- **Advent of Code**: a puzzle a day each December; excellent for data structures and algorithms.
- **Project Euler**: math-flavored programming problems.
- **Kaggle Learn**: short, free data-science courses with notebooks.
- **Your own tedious tasks**: the best practice there is (Section 36).

## Appendix D: Answers to the Try It Yourself Problems

**§1.** Any `Python 3.x.y` is fine; "command not found" or an old 3.9 from the OS is also common. Section 2 fixes it.

**§2.** The first prints the full version string (e.g. `3.15.2 (main, ...) [Clang ...]`). The second prints `False`: on the free-threaded build the GIL is disabled.

**§3.** `uv.lock` lists the exact `requests` version (2.34.2 when this guide was written). `.venv/pyvenv.cfg` has `home = ...` and `version = ...` naming the interpreter the environment uses.

**§4.** `['a', 'b', '', 'c']` (the empty field is kept). `maxsplit` is the maximum number of splits; `-1` means no limit. `"a,b,,c".split(",", 1)` is `['a', 'b,,c']`.

**§5.** (a) `[9, 0, 0]`: `x` and `y` are the same list. (b) `"abc"`: strings are immutable, so `t` was re-pointed. (c) `-3` and `3` (floor division rounds toward minus infinity, and `-3 * 4 + 3 == -9`). (d) `True`: a space is a non-empty string.

**§6.** `ip = line.split()[0]`; `path = line.split('"')[1].split()[1]`; `status = int(line.split('"')[2].split()[0])` gives 401. The f-string prints `'203.0.113.66     401'`.

**§7.** (a) `len(set(ips))` is 3. (b) `Counter(ips).most_common(1)` is `[('192.0.2.1', 3)]`. (c) `dict(Counter(ips).most_common())` is `{'192.0.2.1': 3, '192.0.2.7': 1, '198.51.100.4': 1}`.

**§8.** (a) `[n * n for n in range(1, 10, 2)]` is `[1, 9, 25, 49, 81]`. (b)
```python
def kind(status: int) -> str:
    match status:
        case int(n) if 200 <= n < 300: return "ok"
        case int(n) if 300 <= n < 400: return "redirect"
        case int(n) if 400 <= n < 500: return "client"
        case int(n) if 500 <= n < 600: return "server"
        case _: return "unknown"
```

**§9.** (a) `def clamp(value, low=0, high=100): return max(low, min(value, high))`, called as `clamp(150, low=0, high=100)` (100). (b) It prints `2`: the default set is shared, so after adding 1, 2 and 1 again it holds `{1, 2}`. Fix with `seen=None` and `if seen is None: seen = set()`; then it prints `1`.

**§10.** Running the file prints 42; importing prints nothing. With `json.py` present: `AttributeError: module 'json' has no attribute 'dumps' (consider renaming '.../json.py' since it has the same name as the standard library module named 'json' ...)`.

**§11.**
```python
def parse_size(field):
    if field == "-":
        return 0
    try:
        return int(field)
    except ValueError:
        raise ValueError(f"bad size field: {field!r}") from None
```
The new traceback's last line is `ValueError: bad size field: 'ten'`, and its lowest frame is `parse_size`.

**§12.** Depends on your made-up scores; with 70, 85 and 90, `summary.json` holds `{"average": 81.66666666666667, "count": 3}` (round it if you like).

**§13.**
```python
@dataclass(frozen=True)
class Money:
    amount: int
    currency: str

    def add(self, other: "Money") -> "Money":
        if other.currency != self.currency:
            raise ValueError("currency mismatch")
        return Money(self.amount + other.amount, self.currency)
```
Equality holds, and the set has length 1 because frozen dataclasses are hashable and equal objects hash equally.

**§14.**
```python
def chunks(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]

def retry(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise
        return wrapper
    return decorator
```
(For any iterable, not just lists, `itertools.batched(items, size)` does the chunking.)

**§15.** Fix: `if user is None or user.email is None: raise LookupError(f"no email for {name}")` before the `return`; the checker then narrows both types. With `def mean(values: list[float]) -> float`, the call `mean(["a"])` is reported as an incompatible argument type.

**§16.** With ruff's default rules, the two left after `--fix` are `B006` (mutable default: use `basket=None`) and `E722` (bare `except`: catch `ValueError`, which is what `int(x)` raises). `uvx ruff rule E722` explains why bare `except` is dangerous.

**§17.**
```python
@pytest.mark.parametrize(("value", "expected"),
    [(-5, 0), (0, 0), (50, 50), (100, 100), (150, 100)])
def test_clamp(value, expected):
    assert clamp(value) == expected

def test_clamp_bad_range():
    with pytest.raises(ValueError):
        clamp(5, low=10, high=0)
```
The fix: `if low > high: raise ValueError("low must be <= high")`.

**§18.** For `2026-12-31T23:00` in UTC: London is also `2026-12-31 23:00` (GMT, UTC+0 in winter); Kolkata is `2027-01-01 04:30` (UTC+5:30). Parse with `datetime.fromisoformat(s).replace(tzinfo=ZoneInfo(args.tz))`.

**§19.** Wrap each `requests.get(url, timeout=5)` in `try`/`except requests.RequestException as e: print(url, "ERROR", type(e).__name__)`. The nonexistent host gives `ConnectionError`.

**§20.** Machine-dependent. On the author's 18-core Mac: standard build 2.33 s sequential vs 0.79 s with 4 processes (about 2.9× faster); the free-threaded build with 4 threads won at 0.76 s.

**§21.** Machine-dependent. On the author's Mac with 3.15: `+=` took about 0.059 s and `join` about 0.040 s, so `join` was about 1.5× faster. (CPython has an in-place optimization for `s += ...` that keeps the gap smaller than in many languages; don't rely on it.)

**§22.** `203.0.113.66`, with 150 requests (all of them `POST /login` returning 401).

**§23.** The filter is data logic, so it belongs in `report.py` (or `parse.py`) as a parameter, e.g. `summarize(..., since_hour=None)`, where tests can call it directly; `cli.py` only parses `--since` and passes it along.

**§24.**
```python
def test_stdin(no_user_config, monkeypatch, capsys):
    monkeypatch.setattr("sys.stdin", io.StringIO(GOOD + "\n"))
    assert main(["-", "--no-cache", "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["-"]["requests"] == 1
```
Coverage then lists only line 39 as missing in `cli.py`.

**§25.** `src/tallyho/report.py:65: error: Unsupported operand types for + ("int" and "str")  [operator]`, found without running any test.

**§26.** Add `min_status: int = 0` to `Config`, add `"min_status"` to the known-keys set, validate it is an `int`, and in `summarize()` skip records with `rec.status < min_status`. The test row `("[tallyho]\nmin_status = \"high\"\n", "min_status")` expects a `ConfigError` mentioning the setting.

**§27.** The first run logs `cache miss`, the second `cache hit`. After the `-n 3` run there are two rows: `top` is part of the key, so different settings produce a different cache entry.

**§28.**
```python
import json, sys
data = json.load(sys.stdin)
worst = max((n for s in data.values() for n in s["errors_by_hour"].values()), default=0)
print("ALERT" if worst > 20 else "OK")
sys.exit(1 if worst > 20 else 0)
```
On the sample log it prints `ALERT` (60 errors at 15:00) and `$?` is 1.

**§29.** `entry_points.txt` contains `[console_scripts]` and `tallyho = tallyho:main`, from `[project.scripts]`. `METADATA` lists `Requires-Dist: requests>=2.32` (and `Requires-Python: >=3.12`); dev dependencies don't appear.

**§30.** (a) `192.0.2.17` leads with 6 404s, followed by several clients tied at 5. (b) Status 200 sent the most (about 53.2 MB); 404s about 3.0 MB, 401s 18,000 bytes, and 304 and 500 responses 0 bytes, which makes sense: "not modified" and these errors have no body.

**§31.** One approach: `prefix = datetime.fromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d-")`, then `target = p.with_name(prefix + p.stem.lower().replace(" ", "-") + p.suffix.lower())`, skipping files that already start with a date. Keep the dry-run default.

**§32.** `uv audit` reported no known vulnerabilities when this guide was written. `requests` is pinned to 2.34.2, and each file entry records a `sha256` hash, its size and its upload time alongside the URL.

**§33.** (a) Four jobs, one per Python version in the matrix. (b) `uv sync --locked` fails because the lock file no longer matches `pyproject.toml`. (c) The 3.12, 3.13 and 3.14 jobs fail; `mypy` is the first step to catch it (`frozendict` isn't defined in those versions' builtins), and the tests would fail next.

**§34.** (a) `ModuleNotFoundError: No module named 'requests'`: plain `python3` is a different interpreter (often the system one), not the project's `.venv`. (b) It prints `me`, then `AttributeError: module 'requests' has no attribute 'get'`: your `requests.py` in the current folder shadowed the installed package.

**§35.**
```python
def average_size(lines):
    sizes = [int(line.split()[-1]) for line in lines if line.split()[-1] != "-"]
    if not sizes:
        raise ValueError("no sized lines")
    return sum(sizes) / len(sizes)

def test_average():
    assert average_size(["GET / 200 512", "GET /x 304 -"]) == 512

def test_average_empty():
    with pytest.raises(ValueError, match="no sized lines"):
        average_size(["GET /y 304 -"])
```

**§36.** Open-ended: the reward is a script you actually use.
