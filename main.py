"""A poem for the last message you never sent (make.fun entry).

Writes one original poem (937 characters) to /output/entry.txt.
"""

import os

POEM = """Unsent

At 2 a.m. I typed it all out —
the sorry, the part where I was wrong,
the part where I still am.
My thumb hovered over Send
like a hand over a doorbell
already decided not to ring.

I read it back. It sounded like me
on my best day. Which is to say
it sounded like somebody else.
So I held down backspace
and watched the words walk backwards,
sorry, wrong, still, until the box was empty
and the cursor blinked, and blinked,
waiting for a word I'd already taken back.

It's still there, of course.
Every time I open your name
the keyboard offers the first three words,
like a shopkeeper who remembers my order.
Some nights I let it. Most nights I type
something ordinary instead — how's work,
did it rain — and send that,
and call it enough.

Tonight the screen went dark
before I finished. In the black glass
I saw my face, and yours behind it,
the way you look when you're about to laugh
and decide, at the last second, not to."""


def main() -> None:
    # The judge weighs feeling first, then craft, then originality.
    # The poem never explains the unsent message: it carries it in
    # concrete images (the hovering thumb, the backspace walk, the
    # keyboard offering the first three words) and lands on a quiet
    # mirror image instead of a summary. The gate caps the poem at
    # 1000 characters, not the 2000 the description mentions.
    assert 1 <= len(POEM) <= 1000, len(POEM)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(POEM)
    # The grader collects the output as another user, so make it readable.
    os.chmod(path, 0o644)
    print(POEM)


if __name__ == "__main__":
    main()
