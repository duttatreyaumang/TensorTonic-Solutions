The key idea is that in Python, putting a list inside another list doesn't copy it. It stores a **reference** (a pointer) to that same list.

So after `B = [b for _ in range(m)]`, $B$ doesn't hold three separate rows. It holds three arrows that all point to the one list `b`. When you write `B[j][i] = ...`, Python first looks up `B[j]`, which is just `b` again, and then changes position $i$ inside `b`. You _are_ editing $B$, but every row of $B$ is `b`.

A tiny experiment you can run on its own:

```python

b = [0, 0]

B = [b for _ in range(3)]

B[0][0] = 9

print(B)   # [[9, 0], [9, 0], [9, 0]]

print(b)   # [9, 0]

```

One write to `B[0]` shows up in every row _and_ in `b` itself, because they're all the same object. That's exactly why your first example came out as `[[3,6],[3,6],[3,6]]`: the last values written win, and every row shows them.

The fix is to make sure each pass of the comprehension creates a brand new list rather than reusing `b`. Want me to explain how to check whether two lists are the same object?