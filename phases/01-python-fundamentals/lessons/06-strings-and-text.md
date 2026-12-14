# 06 — Strings & Text

Almost every program reads, cleans or builds text. Here are the tools
you'll reach for most often.

## Strings can't be changed in place

```python
s = "hello"
s[0]          # "h"
s[::-1]       # "olleh"  (reversed)
s + " world"  # a NEW string; s itself is unchanged
s * 3         # "hellohellohello"
```

Because every `+` makes a new string, building a long string with `+=` in
a loop gets slow: each step copies everything built so far. The standard
fix is to collect the pieces in a list and join them once at the end:

```python
parts = []
for item in items:
    parts.append(str(item))
result = "".join(parts)
```

`"separator".join(pieces)` is the fast, normal way to glue text together.

## Methods you'll use every day

```python
"  hi  ".strip()            # "hi"   (also .lstrip() and .rstrip())
"a,b,,c".split(",")         # ["a", "b", "", "c"]
",".join(["a", "b", "c"])   # "a,b,c"
"Hello".lower()             # "hello"
"hello world".title()       # "Hello World"
"hello".replace("l", "L")   # "heLLo"
"hello".startswith("he")    # True
"ell" in "hello"            # True  (is this text inside that text?)
"3".isdigit()               # True
"  ".isspace()              # True
```

## Formatting numbers with f-strings

```python
value = 3.14159
f"{value:.2f}"        # "3.14"        (2 decimal places)
f"{value:>10.2f}"     # "      3.14"  (right-aligned in 10 characters)
f"{'x':<5}|"          # "x    |"      (left-aligned in 5)
f"{42:05d}"           # "00042"       (padded with zeros)
f"{1234567:,}"        # "1,234,567"   (thousands separators)
```

## Regular expressions: the basics

A **regular expression** describes a text pattern, such as "one or more
digits." Python's `re` module searches for them:

```python
import re

re.search(r"\d+", "order #4521")            # finds "4521" (or returns None)
re.findall(r"\d+", "a1 b22 c333")           # ["1", "22", "333"]
re.sub(r"\s+", " ", "too   many   spaces")  # "too many spaces"

m = re.match(r"(\w+)@(\w+)\.com", "ada@example.com")
if m:
    user, domain = m.groups()               # ("ada", "example")
```

A few symbols cover most needs: `\d` is a digit, `\w` is a letter, digit
or underscore, `\s` is whitespace, and `+` means "one or more."

**Rule of thumb:** if `split`, `replace` or `in` can do the job, use them.
They're easier to read. Use `re` when the text has a real *pattern*, like
numbers of any length or optional parts.

## Key takeaways

- Strings never change in place. Build long text with `"".join(...)`, not `+=` in a loop.
- Learn the everyday methods above. You'll use them constantly.
- Use regular expressions for real patterns, and plain methods for everything else.

**Exercise:** `exercises/ex06_strings/`
