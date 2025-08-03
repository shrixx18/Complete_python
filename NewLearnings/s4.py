'''set(keys) → Makes lookups fast (O(1) average time).

You loop through word and check each character against the working set.

If even one character isn’t found → False.

If the loop finishes → all characters are valid → True.'''


def can_type(keys, word):
    work = set(keys)
    for w in word:
        if w not in work:
            return False
    return True
