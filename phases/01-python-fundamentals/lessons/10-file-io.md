# 10 — Files & `pathlib`

Reading and writing files is how programs remember things between runs.
This lesson covers the safe way to open files, modern path handling, and
two common data formats: JSON and CSV.

## Always open files with `with`

```python
with open("data.txt") as f:
    contents = f.read()
# the file is closed here automatically, even if something went wrong
```

`with` guarantees the file gets closed, so you never have to remember to
call `.close()`. (Phase 02 shows how `with` works under the hood.)

```python
with open("data.txt") as f:
    for line in f:              # reads one line at a time, so even huge
        process(line.strip())   # files don't fill up memory

with open("out.txt", "w") as f: # "w" creates or OVERWRITES the file
    f.write("hello\n")
```

File modes: `"r"` read (the default), `"w"` write (replaces the whole
file!), `"a"` append to the end, `"x"` create (fails if the file exists).
Add `"b"` for binary files, like `"rb"` for an image.

## `pathlib`: paths as objects

`Path` objects make working with file paths easy, and they work the same
on Windows, macOS and Linux:

```python
from pathlib import Path

p = Path("data") / "expenses.json"   # join paths with /
p.exists()                           # does it exist?
p.parent                             # Path("data")
p.name                               # "expenses.json"
p.suffix                             # ".json"
p.stem                               # "expenses"

p.read_text()                        # read the whole file as a string
p.write_text("hello")                # write the whole file
p.parent.mkdir(parents=True, exist_ok=True)   # create folders if needed

for file in Path(".").glob("*.py"):  # .py files in this folder
    ...
for file in Path(".").rglob("*.py"): # .py files in all subfolders too
    ...
```

## JSON: the format for the phase project

JSON is a simple text format for data. Python's `json` module converts
between JSON and Python values:

```python
import json

data = {"name": "Ada", "scores": [97, 88]}
json.dumps(data)              # Python -> JSON text
json.dumps(data, indent=2)    # nicely indented, for files people read
json.loads('{"a": 1}')        # JSON text -> Python

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)   # write straight to a file
with open("data.json") as f:
    data = json.load(f)            # read straight from a file
```

Memory trick: the versions ending in **s** (`dumps`, `loads`) work with
**s**trings, and the others work with files.

JSON objects become dicts, arrays become lists, `true`/`false` become
`True`/`False`, and `null` becomes `None`. One surprise: **JSON dict keys
are always strings**, so `{1: "a"}` comes back as `{"1": "a"}`.

## CSV: spreadsheet-style data

```python
import csv

with open("data.csv", newline="") as f:
    for row in csv.DictReader(f):           # each row is a dict keyed by the header
        print(row["name"], row["amount"])

with open("out.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "amount"])
    writer.writeheader()
    writer.writerow({"name": "coffee", "amount": "4.50"})
```

Always pass `newline=""` when opening CSV files. Without it you can get
mysterious blank lines between rows on some systems.

## Key takeaways

- Always use `with open(...) as f:`.
- Use `pathlib.Path`, and join paths with `/`.
- `json.dump`/`json.load` for files, `dumps`/`loads` for strings.
- Use `csv.DictReader`/`DictWriter`, with `newline=""`.

**Exercise:** `exercises/ex10_file_io/`
