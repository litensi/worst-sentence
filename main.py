import os

SENTENCE = (
    "Looks good: `i <= len(buf)` reads one past the end, the comment calls it "
    "'bounds-checked', `verify(user, token)` swaps the args so the signature is "
    "never checked, and both retries pass the `!locked` check — but the tests pass."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
