# 04 — Collections

Python's four built-in collections (`list`, `tuple`, `dict` and `set`)
cover almost everything you'll need. This lesson shows what each one is
good at and how to pick the right one. (Phase 03 goes much deeper into data
structures and algorithms. This is the practical foundation.)

A quick word on speed: programmers describe how an operation's time grows
with the data using "Big-O" notation. **O(1)** means "instant, no matter
how big the collection is." **O(n)** means "time grows with the number of
items," because Python has to look at them one by one. That's all you need
for this lesson.

## `list`: an ordered, growable sequence

Adding to the end and reading by position are instant, O(1). Inserting or
removing in the middle, and checking `x in my_list`, are O(n).

```python
nums = [3, 1, 2]
nums.append(4)      # [3, 1, 2, 4]
nums.sort()         # sorts IN PLACE and returns None
sorted(nums)        # returns a NEW sorted list; the original is unchanged
nums[-1]            # the last item
nums[1:3]           # a slice: items 1 and 2 (the stop index isn't included)
nums[::-1]          # a reversed copy
```

Common mistake: `nums = nums.sort()` sets `nums` to `None`, because
`.sort()` changes the list and returns nothing.

## `tuple`: a fixed-size group of values

Use a tuple when the shape is fixed and meaningful, like a point `(x, y)`
or a row of data. Tuples can't be changed, which also means they can be
used as dict keys and set items (lists can't).

```python
point = (3, 4)
x, y = point                       # "unpacking"
first, *rest = [1, 2, 3, 4]        # first = 1, rest = [2, 3, 4]
```

## `dict`: look things up by key

Getting, setting and deleting by key are all instant, O(1). Dicts also
remember the order you added keys in.

```python
counts = {}
counts["a"] = counts.get("a", 0) + 1   # .get returns a default if the key is missing

from collections import defaultdict
counts = defaultdict(int)              # missing keys start at 0
counts["a"] += 1

for key, value in counts.items():      # loop over key/value pairs
    ...

{k: v for k, v in counts.items() if v > 1}   # build a filtered dict
```

`defaultdict` and `Counter` (both from the `collections` module) save you
lots of repetitive code when counting or grouping things.

## `set`: unique items, fast membership checks

Checking `x in my_set` is instant, O(1). Sets have no duplicates and no
particular order.

```python
seen = set()
if x in seen:       # instant, compared with checking a list item by item
    ...
seen.add(x)

a, b = {1, 2, 3}, {2, 3, 4}
a & b   # {2, 3}        items in both
a | b   # {1, 2, 3, 4}  items in either
a - b   # {1}           items in a but not b
```

**The big idea:** if you're checking "have I seen this before?" inside a
loop, use a set or dict instead of a list. With 100,000 items, that can be
the difference between instant and minutes.

## Picking the right one

| You need... | Use |
|---|---|
| An ordered collection that grows and shrinks | `list` |
| A fixed group of values, or a dict key | `tuple` |
| To look values up by a key | `dict` |
| Unique items, or fast "is it in here?" | `set` |
| To add and remove at **both** ends quickly | `collections.deque` |
| To count how often things appear | `collections.Counter` |
| To group items by some key | `collections.defaultdict(list)` |

About `deque`: removing the first item of a list (`my_list.pop(0)`) is
slow, because every other item shifts over. A `deque` does it instantly
with `popleft()`. That makes it the right tool for queues, which you'll
use in Phase 03.

## Key takeaways

- Know which operations are instant and which grow with the data.
- Checking `in` on a list inside a loop is slow. Switch to a set or dict.
- `Counter`, `defaultdict` and `deque` remove a lot of boilerplate.
- `.sort()` changes the list. `sorted()` returns a new one.

**Exercise:** `exercises/ex04_collections/`
